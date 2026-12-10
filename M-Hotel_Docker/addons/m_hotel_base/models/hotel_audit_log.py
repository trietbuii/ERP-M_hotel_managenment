# -*- coding: utf-8 -*-
import logging
import threading
from datetime import timedelta
from odoo import models, fields, api, _
from odoo.exceptions import UserError
from odoo.http import request
from odoo.tools import config

_logger = logging.getLogger(__name__)


class HotelAuditLog(models.Model):
    _name = 'hotel.audit.log'
    _description = 'Nhật Ký Kiểm Toán An Ninh Hệ Thống (Audit Log)'
    _order = 'create_date desc, id desc'

    action_type = fields.Selection([
        ('login_success', 'Đăng nhập thành công'),
        ('login_fail', 'Đăng nhập thất bại'),
        ('rbac_change', 'Thay đổi phân quyền / Chi nhánh'),
        ('password_change', 'Đổi / Đặt lại mật khẩu'),
        ('sensitive_read', 'Truy cập dữ liệu nhạy cảm (CCCD)'),
        ('record_write', 'Thay đổi dữ liệu nghiệp vụ'),
        ('record_unlink', 'Xóa chứng từ nghiệp vụ'),
        ('security_block', 'Chặn thao tác vi phạm quyền'),
        ('export', 'Xuất dữ liệu (Export)'),
    ], string='Loại sự kiện', required=True, index=True, readonly=True)

    severity = fields.Selection([
        ('info', 'Thông tin'),
        ('warning', 'Cảnh báo'),
        ('critical', 'Trọng yếu / Vi phạm'),
    ], string='Mức độ', default='info', required=True, index=True, readonly=True)

    user_id = fields.Many2one('res.users', string='Tài khoản thực hiện', ondelete='set null', readonly=True, index=True)
    user_login = fields.Char(string='Tên đăng nhập', readonly=True, index=True)
    department_role = fields.Char(string='Bộ phận / Vai trò', readonly=True)
    company_id = fields.Many2one('res.company', string='Cơ sở', ondelete='set null', readonly=True)

    target_model = fields.Char(string='Đối tượng (Model)', readonly=True, index=True)
    target_res_id = fields.Integer(string='ID bản ghi', readonly=True)
    target_name = fields.Char(string='Chứng từ / Đối tượng', readonly=True)

    summary = fields.Char(string='Nội dung sự kiện', required=True, readonly=True)
    old_value = fields.Text(string='Giá trị cũ', readonly=True)
    new_value = fields.Text(string='Giá trị mới', readonly=True)
    ip_address = fields.Char(string='Địa chỉ IP', readonly=True)

    def write(self, vals):
        raise UserError(_("Nhật ký kiểm toán (Audit Log) là dữ liệu bất biến, không được phép chỉnh sửa!"))

    def unlink(self):
        raise UserError(_("Nhật ký kiểm toán (Audit Log) là dữ liệu bất biến, không ai được phép xóa!"))

    @staticmethod
    def _resolve_ip_address():
        try:
            if request and request.httprequest:
                forwarded = request.httprequest.headers.get('X-Forwarded-For')
                if forwarded:
                    return forwarded.split(',')[0].strip()
                return request.httprequest.environ.get('REMOTE_ADDR') or 'unknown'
        except RuntimeError:
            pass
        return 'Internal/CLI'

    @api.model
    def log_event(
        self,
        action_type,
        summary,
        severity='info',
        target_model=False,
        target_res_id=False,
        target_name=False,
        old_value=False,
        new_value=False,
        user=False,
        user_login=False,
        company=False,
        separate_cursor=False,
    ):
        """Ghi 1 bản ghi kiểm toán bất biến; hỗ trợ tách cursor khi giao dịch chính bị rollback."""
        actor = user or self.env.user
        role_label = ''
        if actor and actor.exists():
            role_label = dict(actor._fields['hotel_role'].selection).get(actor.hotel_role, '') if actor.hotel_role else ''
        vals = {
            'action_type': action_type,
            'severity': severity,
            'user_id': actor.id if actor and actor.exists() else False,
            'user_login': user_login or (actor.login if actor and actor.exists() else ''),
            'department_role': role_label or False,
            'company_id': (company.id if company else (self.env.company.id if self.env.company else False)),
            'target_model': target_model,
            'target_res_id': target_res_id or 0,
            'target_name': target_name,
            'summary': summary,
            'old_value': old_value,
            'new_value': new_value,
            'ip_address': self._resolve_ip_address(),
        }

        if separate_cursor:
            if config.get('test_enable') or getattr(threading.current_thread(), 'testing', False):
                return False
            try:
                with self.env.registry.cursor() as log_cr:
                    log_env = api.Environment(log_cr, 1, {})
                    log_env['hotel.audit.log'].sudo().create(vals)
                return True
            except Exception as exc:
                _logger.warning("Không thể ghi Audit Log trên cursor độc lập: %s", exc)
                return False

        try:
            return self.sudo().create(vals)
        except Exception as exc:
            _logger.warning("Không thể ghi Audit Log: %s", exc)
            return False

    @api.model
    def was_recently_logged(self, action_type, user_id, target_model, target_res_id, minutes=5):
        cutoff = fields.Datetime.now() - timedelta(minutes=minutes)
        return bool(self.sudo().search_count([
            ('action_type', '=', action_type),
            ('user_id', '=', user_id),
            ('target_model', '=', target_model),
            ('target_res_id', '=', target_res_id),
            ('create_date', '>=', cutoff),
        ]))


class HotelUserPasswordHistory(models.Model):
    _name = 'hotel.user.password.history'
    _description = 'Lịch Sử Mật Khẩu Đã Dùng (Chống Trùng 3 Lần Gần Nhất)'
    _order = 'id desc'

    user_id = fields.Many2one('res.users', string='Tài khoản', required=True, ondelete='cascade', index=True)
    password_hash = fields.Char(string='Mã băm mật khẩu', required=True)
