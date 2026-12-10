# -*- coding: utf-8 -*-
from odoo import models, fields, api, _
from .res_users import HOTEL_ROLE_SELECTION


class HotelDepartmentRole(models.Model):
    _name = 'hotel.department.role'
    _description = 'Bộ Phận & Ma Trận Phân Quyền Hệ Thống (RBAC)'
    _order = 'sequence asc, id asc'

    sequence = fields.Integer(string='Thứ tự', default=10)
    name = fields.Char(string='Tên Bộ Phận / Vai Trò', required=True)
    code = fields.Selection(HOTEL_ROLE_SELECTION, string='Mã Vai Trò Hệ Thống', required=True)
    group_id = fields.Many2one('res.groups', string='Nhóm Quyền Odoo', required=True, ondelete='restrict')
    color = fields.Integer(string='Màu sắc nhận diện', default=4)

    demo_login = fields.Char(string='Tài khoản Demo chuẩn')
    branch_policy = fields.Char(string='Chính sách Chi nhánh')
    allowed_apps = fields.Char(string='App Switcher hiển thị')
    allowed_menus_summary = fields.Text(string='Các Menu & Phân hệ được phép truy cập')
    restricted_summary = fields.Text(string='Các Phân hệ bị cô lập (Ẩn 100%)')
    description = fields.Text(string='Chức năng & Trách nhiệm nghiệp vụ')

    # Ma trận 10 nhóm chức năng cốt lõi phục vụ đối chiếu RBAC
    perm_room_map = fields.Boolean(string='Sơ đồ Phòng', default=False)
    perm_booking = fields.Boolean(string='Đặt phòng & Check-in', default=False)
    perm_guest = fields.Boolean(string='Hồ sơ Khách hàng', default=False)
    perm_housekeeping = fields.Boolean(string='Dọn buồng phòng', default=False)
    perm_incident = fields.Boolean(string='Sự cố phòng', default=False)
    perm_maintenance = fields.Boolean(string='Thiết bị & Bảo trì', default=False)
    perm_inventory = fields.Boolean(string='Định mức & Kho', default=False)
    perm_purchase = fields.Boolean(string='Mua hàng (PO)', default=False)
    perm_accounting = fields.Boolean(string='Hóa đơn & Thu chi', default=False)
    perm_report_config = fields.Boolean(string='Báo cáo & Quản trị', default=False)

    user_ids = fields.Many2many(
        'res.users',
        string='Nhân sự thuộc Bộ phận',
        compute='_compute_role_relations',
        inverse='_inverse_user_ids',
    )
    user_count = fields.Integer(string='Số tài khoản', compute='_compute_role_relations')

    menu_access_ids = fields.Many2many(
        'ir.ui.menu',
        string='Menu Giao diện được gắn quyền',
        compute='_compute_role_relations',
        inverse='_inverse_menu_access_ids',
    )
    menu_count = fields.Integer(string='Số Menu', compute='_compute_role_relations')

    model_access_ids = fields.One2many(
        'ir.model.access',
        related='group_id.model_access',
        string='Quyền Truy Cập Dữ Liệu (CRUD)',
        readonly=False,
    )

    _code_uniq = models.Constraint(
        'unique(code)',
        'Mỗi mã bộ phận / vai trò RBAC chỉ được định nghĩa duy nhất 1 bản ghi ma trận!'
    )

    def _compute_role_relations(self):
        Users = self.env['res.users'].sudo()
        for rec in self:
            matched_users = Users.search([
                ('active', '=', True),
                ('share', '=', False),
                ('id', '!=', 1),
                ('hotel_role', '=', rec.code),
            ])
            rec.user_ids = matched_users
            rec.user_count = len(matched_users)

            if rec.code == 'manager':
                menus = self.env['ir.ui.menu'].sudo().search([
                    '|',
                    ('id', 'child_of', self.env.ref('m_hotel_base.menu_hotel_root').id),
                    ('group_ids', 'in', rec.group_id.ids),
                ])
            else:
                menus = rec.group_id.sudo().menu_access
            rec.menu_access_ids = menus
            rec.menu_count = len(menus)

    def _inverse_user_ids(self):
        Users = self.env['res.users'].sudo()
        for rec in self:
            current_users = Users.search([
                ('active', '=', True),
                ('share', '=', False),
                ('id', '!=', 1),
                ('hotel_role', '=', rec.code),
            ])
            added_users = rec.user_ids - current_users
            removed_users = current_users - rec.user_ids
            if added_users:
                added_users.write({'hotel_role': rec.code})
            for u in removed_users:
                if not u.has_group('base.group_system'):
                    u.write({'hotel_role': False})

    def _inverse_menu_access_ids(self):
        for rec in self:
            if rec.group_id:
                rec.group_id.sudo().write({'menu_access': [(6, 0, rec.menu_access_ids.ids)]})

    def action_open_department_users(self):
        self.ensure_one()
        action = self.env['ir.actions.actions']._for_xml_id('m_hotel_base.action_hotel_staff_permissions')
        action['name'] = _('Nhân Sự — %s') % self.name
        action['domain'] = [('share', '=', False), ('id', '!=', 1), ('hotel_role', '=', self.code)]
        action['context'] = {
            'default_hotel_role': self.code,
            'from_hotel_rbac_ui': True,
        }
        return action

    @api.model
    def _sync_initial_rbac_environment(self):
        """Đồng bộ vai trò lưu trữ, phạm vi đa chi nhánh cho Ban Giám Đốc/Kế toán và ẩn menu nháp."""
        Users = self.env['res.users'].sudo()
        internal_users = Users.search([('share', '=', False), ('id', '!=', 1), ('active', 'in', [True, False])])
        internal_users._compute_hotel_role()
        internal_users._compute_hotel_branch_scope()
        for u in internal_users:
            self.env.cr.execute(
                "UPDATE res_users SET hotel_role = %s, hotel_branch_scope = %s WHERE id = %s",
                (u.hotel_role or None, u.hotel_branch_scope or 'single', u.id),
            )

        all_companies = self.env['res.company'].sudo().search([])
        group_multi = self.env.ref('base.group_multi_company', raise_if_not_found=False)
        if all_companies:
            multi_branch_users = Users.search([
                ('active', '=', True),
                ('share', '=', False),
                ('hotel_role', 'in', ['manager', 'accountant']),
            ])
            for u in multi_branch_users:
                vals = {'company_ids': [(6, 0, all_companies.ids)]}
                if group_multi:
                    vals['group_ids'] = [(4, group_multi.id)]
                u.with_context(skip_hotel_role_inverse=True).write(vals)

        # Cô lập menu Báo cáo tổng quan (Spreadsheet Dashboard trống) về riêng System Admin nếu có cài
        group_sys = self.env.ref('base.group_system', raise_if_not_found=False)
        dash_menu = self.env.ref('spreadsheet_dashboard.spreadsheet_dashboard_menu_root', raise_if_not_found=False)
        if dash_menu and group_sys:
            dash_menu.sudo().write({'group_ids': [(6, 0, [group_sys.id])]})

        # Thiết lập chính sách độ dài mật khẩu tối thiểu 8 ký tự (auth_password_policy)
        ICP = self.env['ir.config_parameter'].sudo()
        if int(ICP.get_param('auth_password_policy.minlength', 0) or 0) < 8:
            ICP.set_param('auth_password_policy.minlength', '8')

        # Khởi tạo mốc đổi mật khẩu 90 ngày cho các tài khoản chưa có
        self.env.cr.execute(
            "UPDATE res_users SET hotel_password_changed_at = NOW() WHERE hotel_password_changed_at IS NULL AND share = FALSE"
        )
