# -*- coding: utf-8 -*-
from odoo.tests.common import TransactionCase, tagged
from odoo.exceptions import UserError, AccessError


@tagged('post_install', '-at_install')
class TestHotelRbacUI(TransactionCase):

    def setUp(self):
        super().setUp()
        self.Users = self.env['res.users']
        self.DeptRole = self.env['hotel.department.role']
        self.RoomType = self.env['hotel.room.type'].create({
            'name': 'RBAC Test Type',
            'code': 'RBT',
            'base_price_night': 400000.0,
            'base_price_hour': 100000.0,
        })
        self.Room = self.env['hotel.room'].create({
            'name': 'P.RBAC1',
            'floor': 'Tầng 1',
            'room_type_id': self.RoomType.id,
        })

    def test_01_department_matrix_seeded(self):
        """TC01: Đầy đủ 6 bộ phận chuẩn trong Ma trận phân quyền RBAC"""
        roles = self.DeptRole.search([])
        self.assertEqual(
            set(roles.mapped('code')),
            {'manager', 'receptionist', 'housekeeping', 'maintenance', 'stock', 'accountant'},
        )
        mgr_role = self.DeptRole.search([('code', '=', 'manager')], limit=1)
        self.assertTrue(mgr_role.user_count >= 1)
        act = mgr_role.action_open_department_users()
        self.assertEqual(act['res_model'], 'res.users')

    def test_02_role_switching_cleans_old_functional_groups(self):
        """TC02: Đổi vai trò nhân sự trên UI tự động gỡ quyền bộ phận cũ và cấp đúng quyền mới"""
        staff = self.Users.with_context(from_hotel_rbac_ui=True).create({
            'name': 'Nhân Sự Luân Chuyển RBAC',
            'login': 'test_staff_switch_rbac',
            'email': 'test_staff_switch_rbac@m-hotel.vn',
            'hotel_role': 'stock',
        })
        self.assertTrue(staff.has_group('m_hotel_base.group_hotel_stock'))
        self.assertTrue(staff.has_group('stock.group_stock_user'))
        self.assertTrue(staff.has_group('purchase.group_purchase_user'))

        # Luân chuyển sang Bộ phận Buồng phòng -> phải mất quyền Kho & Mua hàng
        staff.write({'hotel_role': 'housekeeping'})
        self.assertEqual(staff.hotel_role, 'housekeeping')
        self.assertTrue(staff.has_group('m_hotel_base.group_hotel_housekeeping'))
        self.assertFalse(staff.has_group('m_hotel_base.group_hotel_stock'))
        self.assertFalse(staff.has_group('stock.group_stock_user'))
        self.assertFalse(staff.has_group('purchase.group_purchase_user'))

    def test_03_branch_scope_and_room_master_protection(self):
        """TC03: Nút cấp quyền đa chi nhánh & khóa sửa giá/cấu hình phòng với nhân viên thường"""
        hk_user = self.Users.with_context(from_hotel_rbac_ui=True).create({
            'name': 'Buồng Phòng Test Khóa Cấu Hình',
            'login': 'test_hk_room_lock',
            'hotel_role': 'housekeeping',
        })
        # Buồng phòng được phép đổi trạng thái phòng nhưng bị chặn sửa giá phòng
        self.Room.with_user(hk_user).action_set_cleaning()
        self.assertEqual(self.Room.status, 'cleaning')
        with self.assertRaises(UserError):
            self.Room.with_user(hk_user).write({'price_night': 999999.0})

        # Kiểm tra cấp đa chi nhánh và thu hồi về 1 chi nhánh
        second_co = self.env['res.company'].create({'name': 'Chi Nhánh RBAC Test'})
        hk_user.action_grant_all_branches()
        self.assertEqual(hk_user.hotel_branch_scope, 'multi')
        self.assertIn(second_co, hk_user.company_ids)

        hk_user.action_restrict_primary_branch()
        self.assertEqual(hk_user.hotel_branch_scope, 'single')
        self.assertEqual(len(hk_user.company_ids), 1)

    def test_04_password_policy_complexity_history_and_timeout(self):
        """TC04: Ép mật khẩu phức tạp >= 8 ký tự, chống trùng 3 mật khẩu cũ & cấu hình auth_timeout"""
        user = self.Users.with_context(from_hotel_rbac_ui=True).create({
            'name': 'Nhân Sự Test Mật Khẩu',
            'login': 'test_pw_policy_user',
            'hotel_role': 'receptionist',
        })
        self.assertTrue(user.hotel_password_changed_at)
        self.assertTrue(user.hotel_password_next_change)
        self.assertFalse(user.hotel_password_expired)

        # Kiểm tra cấu hình auth_timeout trên nhóm Lễ tân & Ban Giám Đốc
        recep_grp = self.env.ref('m_hotel_base.group_hotel_receptionist')
        mgr_grp = self.env.ref('m_hotel_base.group_hotel_manager')
        self.assertEqual(recep_grp.lock_timeout_inactivity, 30)
        self.assertEqual(recep_grp.lock_timeout, 480)
        self.assertEqual(mgr_grp.lock_timeout_inactivity, 30)

        # Chặn mật khẩu ngắn hoặc thiếu ký tự hoa/số/đặc biệt
        for weak_pw in ['123456', 'abcdefgh', 'Abcdefgh', 'Abcdef12']:
            with self.assertRaises(UserError):
                user.write({'hotel_temp_password': weak_pw})

        # Đổi 3 lần mật khẩu mạnh hợp lệ
        for pw in ['Hotel@2026a', 'Hotel@2026b', 'Hotel@2026c']:
            user.write({'hotel_temp_password': pw})
        self.assertEqual(len(user.hotel_password_history_ids), 3)

        # Thử đặt lại mật khẩu trùng 1 trong 3 mật khẩu gần nhất -> phải chặn
        with self.assertRaises(UserError):
            user.write({'hotel_temp_password': 'Hotel@2026a'})

    def test_05_immutable_audit_log_and_sensitive_read(self):
        """TC05: Audit Log ghi vết đổi RBAC, xem CCCD, xuất dữ liệu & bất biến không cho sửa/xóa"""
        manager = self.env.ref('m_hotel_base.group_hotel_manager').user_ids.filtered(lambda u: u.id != 1)[:1]
        recep_user = self.Users.with_context(from_hotel_rbac_ui=True).create({
            'name': 'Lễ Tân Test Audit',
            'login': 'test_audit_recep',
            'hotel_role': 'receptionist',
        })
        Audit = self.env['hotel.audit.log']

        # 1. Manager đổi vai trò nhân sự -> phải sinh log rbac_change
        recep_user.with_user(manager).write({'hotel_role': 'accountant'})
        rbac_logs = Audit.search([('action_type', '=', 'rbac_change'), ('target_name', '=', 'test_audit_recep')])
        self.assertTrue(rbac_logs)

        # 2. Lễ tân mở hồ sơ khách có CCCD -> phải sinh log sensitive_read
        guest = self.env['res.partner'].create({
            'name': 'Khách VIP CCCD Audit',
            'id_card_number': '064099001234',
        })
        recep_user.with_user(manager).write({'hotel_role': 'receptionist'})
        guest.with_user(recep_user).read(['name', 'id_card_number'])
        read_logs = Audit.search([
            ('action_type', '=', 'sensitive_read'),
            ('target_model', '=', 'res.partner'),
            ('target_res_id', '=', guest.id),
        ])
        self.assertTrue(read_logs)

        # 3. Kiểm tra tính bất biến: không được sửa hoặc xóa bản ghi Audit Log
        with self.assertRaises(UserError):
            read_logs[0].with_user(manager).write({'summary': 'Sửa dấu vết'})
        with self.assertRaises(UserError):
            read_logs[0].with_user(manager).unlink()

    def test_06_receptionist_can_create_and_edit_guest(self):
        """TC06: Bộ phận Lễ tân có quyền tạo và cập nhật Hồ sơ Khách hàng nhưng không được xóa"""
        recep_user = self.Users.with_context(from_hotel_rbac_ui=True).create({
            'name': 'Lễ Tân Tạo Khách Test',
            'login': 'test_recep_create_guest',
            'hotel_role': 'receptionist',
        })
        PartnerAsRecep = self.env['res.partner'].with_user(recep_user)
        new_guest = PartnerAsRecep.create({
            'name': 'Khách Hàng Mới Demo',
            'is_company': False,
            'phone': '0911222333',
            'id_card_number': '064200001122',
        })
        self.assertTrue(new_guest.exists())
        new_guest.write({'phone': '0911222444', 'hotel_guest_type': 'vip'})
        self.assertEqual(new_guest.phone, '0911222444')
        self.assertEqual(new_guest.hotel_guest_type, 'vip')
        with self.assertRaises(AccessError):
            new_guest.unlink()
