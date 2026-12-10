# -*- coding: utf-8 -*-
import re
from datetime import timedelta
from odoo import models, fields, api, _
from odoo.exceptions import UserError, AccessDenied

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
        help='Nhập mật khẩu mạnh (>= 8 ký tự, gồm chữ hoa, chữ thường, số & ký tự đặc biệt) và bấm Cập Nhật Mật Khẩu Ngay.',
    )
    hotel_password_changed_at = fields.Datetime(
        string='Đổi mật khẩu gần nhất',
        readonly=True,
        copy=False,
    )
    hotel_password_next_change = fields.Date(
        string='Hạn đổi mật khẩu (90 ngày)',
        compute='_compute_hotel_password_policy_dates',
    )
    hotel_password_expired = fields.Boolean(
        string='Quá hạn 90 ngày',
        compute='_compute_hotel_password_policy_dates',
    )
    hotel_password_history_ids = fields.One2many(
        'hotel.user.password.history',
        'user_id',
        string='Lịch sử mật khẩu đã dùng',
        readonly=True,
    )

    @api.depends('hotel_password_changed_at')
    def _compute_hotel_password_policy_dates(self):
        today = fields.Date.today()
        for user in self:
            if user.hotel_password_changed_at:
                due_date = user.hotel_password_changed_at.date() + timedelta(days=90)
                user.hotel_password_next_change = due_date
                user.hotel_password_expired = today > due_date
            else:
                user.hotel_password_next_change = False
                user.hotel_password_expired = False

    def _check_password_policy(self, passwords):
        super()._check_password_policy(passwords)
        if self.env.context.get('skip_hotel_password_policy'):
            return
        ctx = self._crypt_context()
        for idx, password in enumerate(passwords):
            if not password:
                continue
            has_upper = bool(re.search(r'[A-Z]', password))
            has_lower = bool(re.search(r'[a-z]', password))
            has_digit = bool(re.search(r'[0-9]', password))
            has_special = bool(re.search(r'[^A-Za-z0-9\s]', password))
            if not (has_upper and has_lower and has_digit and has_special):
                raise UserError(_(
                    "Mật khẩu chưa đạt chuẩn bảo mật M-Hotel! Yêu cầu:\n"
                    "- Độ dài tối thiểu 8 ký tự\n"
                    "- Bao gồm ít nhất 1 chữ hoa (A-Z), 1 chữ thường (a-z), 1 chữ số (0-9) và 1 ký tự đặc biệt (@, #, $, *, !...)."
                ))
            target_user = self[idx] if idx < len(self) else False
            if target_user and target_user.id and 'hotel.user.password.history' in self.env:
                recent_hashes = self.env['hotel.user.password.history'].sudo().search([
                    ('user_id', '=', target_user.id),
                ], order='id desc', limit=3)
                for hist in recent_hashes:
                    if hist.password_hash and ctx.verify(password, hist.password_hash):
                        raise UserError(_("Mật khẩu mới không được trùng lặp với 3 mật khẩu đã sử dụng gần nhất!"))

    def _set_password(self):
        plain_passwords = list(self.mapped('password'))
        super()._set_password()
        if not self.env.context.get('skip_hotel_password_policy') and 'hotel.user.password.history' in self.env:
            History = self.env['hotel.user.password.history'].sudo()
            now_dt = fields.Datetime.now()
            for user, plain_pw in zip(self, plain_passwords):
                if not plain_pw or not user.id:
                    continue
                self.env.cr.execute(
                    "UPDATE res_users SET hotel_password_changed_at = %s WHERE id = %s",
                    (now_dt, user.id),
                )
                user.invalidate_recordset(['hotel_password_changed_at'])
                # Lấy hash đã băm PBKDF2-SHA512 để lưu đối chiếu chống trùng
                self.env.cr.execute("SELECT password FROM res_users WHERE id = %s", (user.id,))
                row = self.env.cr.fetchone()
                pw_hash = row[0] if row else False
                if pw_hash:
                    History.create({'user_id': user.id, 'password_hash': pw_hash})
                    old_entries = History.search([('user_id', '=', user.id)], order='id desc', offset=3)
                    if old_entries:
                        old_entries.unlink()
                if 'hotel.audit.log' in self.env and not self.env.context.get('install_mode'):
                    self.env['hotel.audit.log'].log_event(
                        action_type='password_change',
                        severity='warning',
                        target_model='res.users',
                        target_res_id=user.id,
                        target_name=user.login,
                        summary=_("Cập nhật / Đặt lại mật khẩu cho tài khoản %s") % user.login,
                    )

    def _login(self, credential, user_agent_env):
        login_name = credential.get('login') if isinstance(credential, dict) else ''
        try:
            auth_info = super()._login(credential, user_agent_env)
        except AccessDenied:
            if 'hotel.audit.log' in self.env:
                self.env['hotel.audit.log'].log_event(
                    action_type='login_fail',
                    severity='warning',
                    target_model='res.users',
                    target_name=login_name or 'unknown',
                    user_login=login_name or 'unknown',
                    summary=_("Đăng nhập thất bại cho tài khoản '%s'") % (login_name or 'unknown'),
                    separate_cursor=True,
                )
            raise

        if 'hotel.audit.log' in self.env and auth_info and auth_info.get('uid'):
            logged_user = self.sudo().browse(auth_info['uid'])
            if logged_user.exists() and not logged_user.share:
                self.env['hotel.audit.log'].log_event(
                    action_type='login_success',
                    severity='info',
                    target_model='res.users',
                    target_res_id=logged_user.id,
                    target_name=logged_user.login,
                    user=logged_user,
                    user_login=logged_user.login,
                    company=logged_user.company_id,
                    summary=_("Đăng nhập thành công vào hệ thống (%s)") % (auth_info.get('auth_method') or 'password'),
                    separate_cursor=True,
                )
        return auth_info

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
                base_login = re.sub(r'[^A-Za-z0-9]', '', vals.get('login') or 'User') or 'User'
                vals['password'] = f"{base_login[:1].upper()}{base_login[1:] or 'hotel'}@2026"
        users = super().create(vals_list)
        for user, vals in zip(users, vals_list):
            if vals.get('hotel_role'):
                user._inverse_hotel_role()
        return users

    def write(self, vals):
        temp_pw = vals.pop('hotel_temp_password', False)
        if temp_pw and not vals.get('password'):
            vals['password'] = temp_pw
        old_roles = {u.id: u.hotel_role for u in self} if 'hotel_role' in vals else {}
        res = super().write(vals)
        if old_roles and not self.env.su and 'hotel.audit.log' in self.env:
            for user in self:
                prev_role = old_roles.get(user.id)
                if prev_role != user.hotel_role:
                    self.env['hotel.audit.log'].log_event(
                        action_type='rbac_change',
                        severity='warning',
                        target_model='res.users',
                        target_res_id=user.id,
                        target_name=user.login,
                        summary=_("Thay đổi vai trò bộ phận RBAC cho tài khoản %s") % user.login,
                        old_value=str(prev_role or 'Chưa phân bộ phận'),
                        new_value=str(user.hotel_role or 'Chưa phân bộ phận'),
                    )
        return res

    def action_grant_all_branches(self):
        """Cấp quyền làm việc và chuyển đổi trên toàn bộ các chi nhánh khách sạn."""
        all_companies = self.env['res.company'].sudo().search([])
        group_multi = self.env.ref('base.group_multi_company', raise_if_not_found=False)
        for user in self:
            old_scope = user.hotel_branch_scope
            vals = {'company_ids': [(6, 0, all_companies.ids)]}
            if group_multi:
                vals['group_ids'] = [(4, group_multi.id)]
            user.with_context(skip_hotel_role_inverse=True).write(vals)
            if 'hotel.audit.log' in self.env:
                self.env['hotel.audit.log'].log_event(
                    action_type='rbac_change',
                    severity='warning',
                    target_model='res.users',
                    target_res_id=user.id,
                    target_name=user.login,
                    summary=_("Cấp quyền liên chi nhánh (Gia Lai & Vũng Tàu) cho %s") % user.login,
                    old_value=old_scope,
                    new_value='multi',
                )

    def action_restrict_primary_branch(self):
        """Cô lập tài khoản chỉ thao tác dữ liệu tại chi nhánh làm việc chính (company_id)."""
        group_multi = self.env.ref('base.group_multi_company', raise_if_not_found=False)
        for user in self:
            old_scope = user.hotel_branch_scope
            vals = {'company_ids': [(6, 0, [user.company_id.id])]}
            if group_multi and user.hotel_role not in ('manager', 'accountant'):
                vals['group_ids'] = [(3, group_multi.id)]
            user.with_context(skip_hotel_role_inverse=True).write(vals)
            if 'hotel.audit.log' in self.env:
                self.env['hotel.audit.log'].log_event(
                    action_type='rbac_change',
                    severity='info',
                    target_model='res.users',
                    target_res_id=user.id,
                    target_name=user.login,
                    summary=_("Cô lập về 1 chi nhánh chính cho %s") % user.login,
                    old_value=old_scope,
                    new_value='single',
                )

    def action_apply_hotel_password(self):
        self.ensure_one()
        if self.hotel_temp_password:
            self.write({
                'password': self.hotel_temp_password,
                'hotel_temp_password': False,
            })
        elif not (self.hotel_password_changed_at and (fields.Datetime.now() - self.hotel_password_changed_at).total_seconds() <= 5):
            raise UserError(_("Vui lòng nhập mật khẩu mới vào ô 'Mật khẩu khởi tạo / đặt lại' trước khi bấm cập nhật!"))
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
