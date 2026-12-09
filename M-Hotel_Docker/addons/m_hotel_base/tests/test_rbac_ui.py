# -*- coding: utf-8 -*-
from odoo.tests.common import TransactionCase, tagged
from odoo.exceptions import UserError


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
