# -*- coding: utf-8 -*-
from odoo import models, fields, api, _
from odoo.exceptions import UserError

class HotelRoom(models.Model):
    _name = 'hotel.room'
    _description = 'Phòng Khách Sạn'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'company_id asc, floor asc, name asc'

    name = fields.Char(string='Số phòng', required=True, tracking=True)
    floor = fields.Char(string='Tầng', required=True, default='Tầng 1')
    room_type_id = fields.Many2one('hotel.room.type', string='Hạng phòng', required=True, tracking=True)
    company_id = fields.Many2one('res.company', string='Cơ sở / Chi nhánh', default=lambda self: self.env.company, required=True)
    
    status = fields.Selection([
        ('available', 'Sẵn sàng'),
        ('reserved', 'Đã đặt trước'),
        ('occupied', 'Đang có khách'),
        ('cleaning', 'Cần dọn dẹp'),
        ('maintenance', 'Bảo trì / Sửa chữa'),
        ('out_of_service', 'Khóa tạm thời'),
    ], string='Trạng thái phòng', default='available', tracking=True, required=True)

    current_guest = fields.Char(string='Khách lưu trú hiện tại', tracking=True)
    
    price_night = fields.Float(string='Giá theo đêm (VNĐ)', digits=(16, 0), related='room_type_id.base_price_night', readonly=False, store=True)
    price_hour = fields.Float(string='Giá theo giờ (VNĐ)', digits=(16, 0), related='room_type_id.base_price_hour', readonly=False, store=True)
    
    note = fields.Text(string='Ghi chú đặc biệt')
    color = fields.Integer(string='Color Index', compute='_compute_color')
    can_edit_master = fields.Boolean(string='Được sửa cấu hình phòng', compute='_compute_can_edit_master')
    active = fields.Boolean(string='Còn sử dụng', default=True)

    _name_company_uniq = models.Constraint(
        'unique(name, company_id)',
        'Số phòng phải là duy nhất tại mỗi cơ sở / chi nhánh!'
    )

    @api.depends('status')
    def _compute_color(self):
        color_map = {
            'available': 10,       # Green
            'reserved': 3,         # Yellow/Orange
            'occupied': 1,         # Red
            'cleaning': 4,         # Blue
            'maintenance': 2,      # Orange/Brown
            'out_of_service': 8,   # Dark/Gray
        }
        for rec in self:
            rec.color = color_map.get(rec.status, 0)

    def _compute_can_edit_master(self):
        is_mgr = self.env.user.has_group('m_hotel_base.group_hotel_manager')
        for rec in self:
            rec.can_edit_master = is_mgr

    def write(self, vals):
        master_fields = {'name', 'room_type_id', 'floor', 'company_id', 'price_night', 'price_hour'}
        touched_master = master_fields & set(vals.keys())
        if touched_master and not self.env.su and not self.env.user.has_group('m_hotel_base.group_hotel_manager'):
            if 'hotel.audit.log' in self.env:
                self.env['hotel.audit.log'].log_event(
                    action_type='security_block',
                    severity='critical',
                    target_model='hotel.room',
                    target_res_id=self[:1].id if self else False,
                    target_name=", ".join(self.mapped('name')),
                    summary=_("Chặn thao tác sửa thông số gốc / giá phòng trái phép (%s)") % ", ".join(sorted(touched_master)),
                    new_value=str({k: vals[k] for k in sorted(touched_master)}),
                    company=self[:1].company_id if self else False,
                    separate_cursor=True,
                )
            raise UserError(_("Chỉ Ban Giám Đốc / Quản lý khách sạn mới có quyền thay đổi cấu hình gốc và đơn giá niêm yết của phòng!"))

        old_statuses = {rec.id: rec.status for rec in self} if 'status' in vals else {}
        res = super().write(vals)
        if old_statuses and not self.env.su and 'hotel.audit.log' in self.env:
            for rec in self:
                prev = old_statuses.get(rec.id)
                if prev and prev != rec.status:
                    self.env['hotel.audit.log'].log_event(
                        action_type='record_write',
                        severity='info',
                        target_model='hotel.room',
                        target_res_id=rec.id,
                        target_name=rec.name,
                        summary=_("Đổi trạng thái phòng %s") % rec.name,
                        old_value=prev,
                        new_value=rec.status,
                        company=rec.company_id,
                    )
        return res

    def action_set_available(self):
        self.write({'status': 'available', 'current_guest': False})

    def action_set_cleaning(self):
        self.write({'status': 'cleaning'})

    def action_set_maintenance(self):
        self.write({'status': 'maintenance'})

    def action_set_out_of_service(self):
        self.write({'status': 'out_of_service'})
