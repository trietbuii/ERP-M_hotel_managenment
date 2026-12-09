# -*- coding: utf-8 -*-
from odoo import models, fields, api, _
from odoo.exceptions import ValidationError

class HotelSupplyNorm(models.Model):
    _name = 'hotel.supply.norm'
    _description = 'Định Mức Vật Tư Tiêu Hao Buồng Phòng'
    _order = 'room_type_id asc, product_id asc'

    name = fields.Char(string='Tên định mức', compute='_compute_name', store=True)
    room_type_id = fields.Many2one('hotel.room.type', string='Hạng phòng áp dụng', required=True, ondelete='cascade')
    company_id = fields.Many2one('res.company', string='Cơ sở', default=lambda self: self.env.company)
    
    product_id = fields.Many2one('product.product', string='Vật tư tiêu hao', required=True,
                                 domain="['|', ('is_hotel_supply', '=', True), ('is_hotel_minibar', '=', True)]")
    uom_id = fields.Many2one('uom.uom', string='Đơn vị tính', related='product_id.uom_id', readonly=True)
    quantity = fields.Float(string='Định mức 1 lượt dọn', default=1.0, required=True)
    
    task_type = fields.Selection([
        ('all', 'Mọi loại dọn dẹp'),
        ('checkout_clean', 'Chỉ dọn sau khi trả phòng (Check-out)'),
        ('stayover_clean', 'Dọn phòng khách đang ở'),
        ('deep_clean', 'Tổng vệ sinh định kỳ'),
    ], string='Áp dụng cho lượt', default='all', required=True)

    @api.depends('room_type_id', 'product_id', 'quantity')
    def _compute_name(self):
        for rec in self:
            rec.name = f"{rec.room_type_id.name} - {rec.product_id.name} ({rec.quantity})"

    @api.constrains('quantity')
    def _check_positive_quantity(self):
        for rec in self:
            if (rec.quantity or 0.0) <= 0.0:
                raise ValidationError(_("Định mức vật tư cho 1 lượt dọn phải lớn hơn 0!"))

    @api.constrains('room_type_id', 'product_id', 'task_type', 'company_id')
    def _check_unique_norm(self):
        for rec in self:
            domain = [
                ('id', '!=', rec.id),
                ('room_type_id', '=', rec.room_type_id.id),
                ('product_id', '=', rec.product_id.id),
                ('task_type', '=', rec.task_type),
                ('company_id', '=', rec.company_id.id if rec.company_id else False),
            ]
            if self.search_count(domain):
                raise ValidationError(
                    _("Định mức cho hạng phòng '%(rt)s', vật tư '%(prod)s' (%(task)s) tại cơ sở này đã tồn tại! Vui lòng cập nhật dòng hiện có thay vì tạo trùng.") % {
                        'rt': rec.room_type_id.name,
                        'prod': rec.product_id.name,
                        'task': dict(self._fields['task_type'].selection).get(rec.task_type, rec.task_type),
                    }
                )


class HotelTaskSupplyConsumed(models.Model):
    _name = 'hotel.task.supply.consumed'
    _description = 'Chi Tiết Vật Tư Đã Tiêu Hao Cho Lượt Dọn'
    _order = 'date desc'

    task_id = fields.Many2one('hotel.housekeeping.task', string='Nhiệm vụ dọn buồng', required=True, ondelete='cascade')
    room_id = fields.Many2one('hotel.room', string='Phòng', related='task_id.room_id', store=True)
    company_id = fields.Many2one('res.company', string='Cơ sở / Chi nhánh', related='task_id.company_id', store=True, readonly=True)
    product_id = fields.Many2one('product.product', string='Vật tư', required=True)
    quantity = fields.Float(string='Số lượng xuất', required=True)
    uom_id = fields.Many2one('uom.uom', string='ĐVT', related='product_id.uom_id')
    date = fields.Datetime(string='Thời điểm xuất dùng', default=fields.Datetime.now)
