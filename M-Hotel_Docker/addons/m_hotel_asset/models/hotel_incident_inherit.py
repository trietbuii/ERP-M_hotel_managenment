# -*- coding: utf-8 -*-
from odoo import api, models, fields, _

class HotelIncident(models.Model):
    _inherit = 'hotel.incident'

    maintenance_request_id = fields.Many2one('maintenance.request', string='Phiếu bảo trì Kỹ thuật', readonly=True)

    @api.model
    def _ensure_maintenance_vi_translations(self):
        """Bảo đảm tên menu, action & nhãn thời lượng Bảo dưỡng có bản dịch tiếng Việt chuẩn."""
        targets = [
            ('maintenance.maintenance_request_reporting', 'Phân Tích Yêu Cầu Bảo Dưỡng'),
            ('maintenance.maintenance_request_action_reports', 'Phân Tích Yêu Cầu Bảo Dưỡng'),
        ]
        for xmlid, vi_label in targets:
            rec = self.env.ref(xmlid, raise_if_not_found=False)
            if rec:
                rec.sudo().update_field_translations('name', {'vi_VN': vi_label})

        dur_field = self.env['ir.model.fields'].sudo().search([
            ('model', '=', 'maintenance.request'),
            ('name', '=', 'duration'),
        ], limit=1)
        if dur_field:
            dur_field.update_field_translations('field_description', {'vi_VN': 'Thời lượng (giờ)'})

    def action_create_maintenance_request(self):
        """Chuyển giao sự cố sang phân hệ Bảo trì (Maintenance)"""
        self.ensure_one()
        if self.maintenance_request_id:
            return self.action_view_maintenance_request()

        m_request = self.env['maintenance.request'].sudo().create({
            'name': f"[{self.room_id.name}] {self.title}",
            'company_id': self.company_id.id,
            'room_id': self.room_id.id,
            'incident_id': self.id,
            'owner_user_id': self.env.user.id,
            'description': self.description or self.title,
            'priority': '3' if self.severity == 'critical' else ('2' if self.severity == 'medium' else '1'),
        })
        self.maintenance_request_id = m_request.id
        self.state = 'in_progress'
        if self.env.user.has_group('m_hotel_base.group_hotel_maintenance') or self.env.user.has_group('m_hotel_base.group_hotel_manager'):
            return self.action_view_maintenance_request()
        return True

    def action_view_maintenance_request(self):
        self.ensure_one()
        return {
            'name': _('Phiếu Bảo Trì Kỹ Thuật'),
            'type': 'ir.actions.act_window',
            'res_model': 'maintenance.request',
            'view_mode': 'form',
            'res_id': self.maintenance_request_id.id,
            'target': 'current',
        }
