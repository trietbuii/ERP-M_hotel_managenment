# -*- coding: utf-8 -*-
from odoo import models, fields, _

class ResPartner(models.Model):
    _inherit = 'res.partner'

    id_card_number = fields.Char(string='CCCD / Hộ chiếu', index=True)
    nationality_id = fields.Many2one('res.country', string='Quốc tịch')
    gender = fields.Selection([
        ('male', 'Nam'),
        ('female', 'Nữ'),
        ('other', 'Khác')
    ], string='Giới tính')
    birthdate = fields.Date(string='Ngày sinh')
    
    hotel_guest_type = fields.Selection([
        ('standard', 'Khách tiêu chuẩn'),
        ('vip', 'Khách VIP'),
        ('blacklisted', 'Cảnh báo / Hạn chế'),
    ], string='Phân loại khách', default='standard')
    
    hotel_notes = fields.Text(string='Ghi chú lưu trú & Sở thích')

    def read(self, fields=None, load='_classic_read'):
        res = super().read(fields=fields, load=load)
        if (
            not self.env.su
            and not self.env.context.get('skip_audit_log')
            and len(self) == 1
            and fields
            and 'id_card_number' in fields
            and res
            and res[0].get('id_card_number')
            and 'hotel.audit.log' in self.env
        ):
            Audit = self.env['hotel.audit.log']
            rec_id = res[0]['id']
            if not Audit.was_recently_logged('sensitive_read', self.env.user.id, 'res.partner', rec_id, minutes=5):
                Audit.log_event(
                    action_type='sensitive_read',
                    severity='warning',
                    target_model='res.partner',
                    target_res_id=rec_id,
                    target_name=res[0].get('name') or str(rec_id),
                    summary=_("Xem hồ sơ khách hàng có dữ liệu định danh CCCD/Hộ chiếu"),
                )
        return res

    def export_data(self, fields_to_export):
        res = super().export_data(fields_to_export)
        if not self.env.su and 'hotel.audit.log' in self.env:
            self.env['hotel.audit.log'].log_event(
                action_type='export',
                severity='warning',
                target_model='res.partner',
                target_name=_("Xuất %s hồ sơ Liên hệ/Khách hàng") % len(self),
                summary=_("Xuất danh sách khách hàng (%s bản ghi) gồm các cột: %s") % (
                    len(self), ", ".join(fields_to_export[:8])
                ),
            )
        return res
