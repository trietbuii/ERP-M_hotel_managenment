# -*- coding: utf-8 -*-
from odoo import models, fields, api, _
from odoo.exceptions import UserError

HOTEL_ROLE_SELECTION = [
    ('manager', 'Ban Giám Đốc (Toàn quyền)'),
    ('receptionist', 'Bộ phận Lễ tân'),
    ('housekeeping', 'Bộ phận Buồng phòng'),
    ('maintenance', 'Bộ phận Kỹ thuật & Bảo trì'),
    ('stock', 'Bộ phận Kho & Mua hàng'),
    ('accountant', 'Bộ phận Tài chính - Kế toán'),
]

ROLE_TO_GROUP_XMLID = {
    'manager': 'm_hotel_base.group_hotel_manager',
    'receptionist': 'm_hotel_base.group_hotel_receptionist',
    'housekeeping': 'm_hotel_base.group_hotel_housekeeping',
    'maintenance': 'm_hotel_base.group_hotel_maintenance',
    'stock': 'm_hotel_base.group_hotel_stock',
    'accountant': 'm_hotel_base.group_hotel_accountant',
}

ROLE_SUMMARY_MAP = {
    'manager': (10, 'Toàn quyền 9 phân hệ M-Hotel, Cấu hình, Phân quyền & Báo cáo hợp nhất đa chi nhánh'),
    'receptionist': (4, 'Sơ đồ phòng, Đặt phòng, Check-in/out, Hồ sơ khách hàng, Báo sự cố & Xuất hóa đơn thu tiền'),
    'housekeeping': (3, 'Sơ đồ phòng trực quan, Bảng nhiệm vụ dọn buồng phòng & Báo cáo/nghiệm thu sự cố'),
    'maintenance': (2, 'Sơ đồ phòng (chỉ xem), Thiết bị theo phòng, Phiếu sửa chữa/bảo dưỡng & Xử lý sự cố kỹ thuật'),
    'stock': (9, 'Định mức vật tư tiêu hao, Nhật ký xuất vật tư phòng, Danh mục vật tư, Mua hàng (PO) & Kho vận'),
    'accountant': (5, 'Hóa đơn khách hàng (INV), Công nợ nhà cung cấp (BILL), Đối soát đặt phòng & Báo cáo Pivot/Graph'),
}

AUXILIARY_FUNCTIONAL_GROUP_XMLIDS = [
    'account.group_account_invoice',
    'account.group_account_manager',
    'account.group_account_readonly',
    'stock.group_stock_user',
    'stock.group_stock_manager',
    'purchase.group_purchase_user',
    'purchase.group_purchase_manager',
    'maintenance.group_equipment_manager',
    'base.group_erp_manager',
]


class ResUsers(models.Model):
    _inherit = 'res.users'

    hotel_role = fields.Selection(
        HOTEL_ROLE_SELECTION,
        string='Bộ phận / Vai trò',
        compute='_compute_hotel_role',
        inverse='_inverse_hotel_role',
        store=True,
        readonly=False,
        index=True,
    )
    hotel_role_color = fields.Integer(
        string='Mã màu vai trò',
        compute='_compute_hotel_access_summary',
    )
    hotel_access_summary = fields.Char(
        string='Phạm vi phân hệ được cấp',
        compute='_compute_hotel_access_summary',
    )
    hotel_branch_scope = fields.Selection(
        [
            ('single', '1 Chi nhánh cố định'),
            ('multi', 'Liên chi nhánh (Đa cơ sở)'),
        ],
        string='Phạm vi chi nhánh',
        compute='_compute_hotel_branch_scope',
        store=True,
    )
    hotel_temp_password = fields.Char(
        string='Mật khẩu khởi tạo / đặt lại',
        copy=False,
        help='Nhập mật khẩu mới và bấm Cập Nhật Mật Khẩu (hoặc lưu khi tạo tài khoản mới).',
    )

    @api.depends('group_ids')
    def _compute_hotel_role(self):
        role_groups = []
        for role_key in ['manager', 'receptionist', 'housekeeping', 'maintenance', 'stock', 'accountant']:
            grp = self.env.ref(ROLE_TO_GROUP_XMLID[role_key], raise_if_not_found=False)
            if grp:
                role_groups.append((role_key, grp))

        for user in self:
            matched = False
            for role_key, grp in role_groups:
                if grp in user.group_ids:
                    matched = role_key
                    break
            user.hotel_role = matched

    def _inverse_hotel_role(self):
        if self.env.context.get('skip_hotel_role_inverse'):
            return

        group_user = self.env.ref('base.group_user', raise_if_not_found=False)
        group_multi = self.env.ref('base.group_multi_company', raise_if_not_found=False)
        group_sys = self.env.ref('base.group_system', raise_if_not_found=False)

        hotel_groups = [
            self.env.ref(xmlid, raise_if_not_found=False)
            for xmlid in ROLE_TO_GROUP_XMLID.values()
        ]
        hotel_groups = [g for g in hotel_groups if g]

        aux_groups = [
            self.env.ref(xmlid, raise_if_not_found=False)
            for xmlid in AUXILIARY_FUNCTIONAL_GROUP_XMLIDS
        ]
        aux_groups = [g for g in aux_groups if g]

        all_companies = self.env['res.company'].sudo().search([])

        for user in self:
            if user.id == self.env.ref('base.user_root').id:
                continue
            is_target_sys = bool(group_sys and group_sys in user.group_ids)
            if is_target_sys and not self.env.su and not self.env.user.has_group('base.group_system'):
                raise UserError(_("Chỉ Quản trị viên hệ thống (System Admin) mới được phép thay đổi nhóm quyền của tài khoản Quản trị hệ thống!"))

            cmds = []
            for g in hotel_groups:
                cmds.append((3, g.id))
            if not is_target_sys:
                for g in aux_groups:
                    cmds.append((3, g.id))

            if group_user and not user.share:
                cmds.append((4, group_user.id))

            if user.hotel_role:
                target_grp = self.env.ref(ROLE_TO_GROUP_XMLID[user.hotel_role], raise_if_not_found=False)
                if target_grp:
                    cmds.append((4, target_grp.id))

            write_vals = {'group_ids': cmds}
            if user.hotel_role == 'manager' and all_companies:
                write_vals['company_ids'] = [(6, 0, all_companies.ids)]
                if group_multi:
                    cmds.append((4, group_multi.id))

            user.with_context(skip_hotel_role_inverse=True).write(write_vals)

    @api.depends('hotel_role')
    def _compute_hotel_access_summary(self):
        for user in self:
            color, summary = ROLE_SUMMARY_MAP.get(
                user.hotel_role,
                (0, 'Chưa gán bộ phận M-Hotel — Chỉ có quyền nhân viên cơ bản'),
            )
            user.hotel_role_color = color
            user.hotel_access_summary = summary

    @api.depends('company_ids')
    def _compute_hotel_branch_scope(self):
        for user in self:
            user.hotel_branch_scope = 'multi' if len(user.company_ids) > 1 else 'single'

    @api.model_create_multi
    def create(self, vals_list):
        from_rbac_ui = self.env.context.get('from_hotel_rbac_ui')
        for vals in vals_list:
            temp_pw = vals.pop('hotel_temp_password', False)
            if temp_pw and not vals.get('password'):
                vals['password'] = temp_pw
            elif from_rbac_ui and not vals.get('password'):
                vals['password'] = vals.get('login') or 'admin'
        users = super().create(vals_list)
        for user, vals in zip(users, vals_list):
            if vals.get('hotel_role'):
                user._inverse_hotel_role()
        return users

    def write(self, vals):
        temp_pw = vals.pop('hotel_temp_password', False)
        if temp_pw and not vals.get('password'):
            vals['password'] = temp_pw
        return super().write(vals)

    def action_grant_all_branches(self):
        """Cấp quyền làm việc và chuyển đổi trên toàn bộ các chi nhánh khách sạn."""
        all_companies = self.env['res.company'].sudo().search([])
        group_multi = self.env.ref('base.group_multi_company', raise_if_not_found=False)
        for user in self:
            vals = {'company_ids': [(6, 0, all_companies.ids)]}
            if group_multi:
                vals['group_ids'] = [(4, group_multi.id)]
            user.with_context(skip_hotel_role_inverse=True).write(vals)

    def action_restrict_primary_branch(self):
        """Cô lập tài khoản chỉ thao tác dữ liệu tại chi nhánh làm việc chính (company_id)."""
        group_multi = self.env.ref('base.group_multi_company', raise_if_not_found=False)
        for user in self:
            vals = {'company_ids': [(6, 0, [user.company_id.id])]}
            if group_multi and user.hotel_role not in ('manager', 'accountant'):
                vals['group_ids'] = [(3, group_multi.id)]
            user.with_context(skip_hotel_role_inverse=True).write(vals)

    def action_apply_hotel_password(self):
        self.ensure_one()
        if not self.hotel_temp_password:
            raise UserError(_("Vui lòng nhập mật khẩu mới vào ô 'Mật khẩu khởi tạo / đặt lại' trước khi bấm cập nhật!"))
        self.write({
            'password': self.hotel_temp_password,
            'hotel_temp_password': False,
        })
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': _('Đã cập nhật mật khẩu'),
                'message': _('Mật khẩu của tài khoản %s đã được cập nhật thành công.') % self.login,
                'type': 'success',
                'sticky': False,
            },
        }
