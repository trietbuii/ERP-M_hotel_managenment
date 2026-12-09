# -*- coding: utf-8 -*-
from datetime import datetime, time, timedelta
import pytz
from odoo import models, fields, api, _
from odoo.exceptions import ValidationError, UserError

class HotelBooking(models.Model):
    _name = 'hotel.booking'
    _description = 'Phiếu Đặt Phòng Khách Sạn'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'create_date desc, id desc'

    name = fields.Char(string='Mã đặt phòng', required=True, copy=False, readonly=True,
                       default=lambda self: _('Mới'), tracking=True)
    
    partner_id = fields.Many2one('res.partner', string='Khách hàng', required=True, tracking=True)
    phone = fields.Char(string='Số điện thoại', related='partner_id.phone', readonly=False, store=True)
    email = fields.Char(string='Email', related='partner_id.email', readonly=False, store=True)
    id_card_number = fields.Char(string='CCCD / Hộ chiếu', related='partner_id.id_card_number', readonly=False)
    
    company_id = fields.Many2one('res.company', string='Cơ sở / Chi nhánh',
                                 default=lambda self: self.env.company, required=True)
    room_id = fields.Many2one('hotel.room', string='Phòng xếp chỗ', required=True, tracking=True)
    room_type_id = fields.Many2one('hotel.room.type', string='Hạng phòng',
                                  related='room_id.room_type_id', store=True, readonly=True)
    
    rent_type = fields.Selection([
        ('night', 'Thuê theo đêm'),
        ('hour', 'Thuê theo giờ'),
    ], string='Hình thức thuê', default='night', required=True, tracking=True)

    # Thuê theo đêm
    check_in = fields.Datetime(string='Ngày giờ nhận phòng', default=fields.Datetime.now, tracking=True)
    check_out = fields.Datetime(string='Ngày giờ trả phòng', default=lambda self: fields.Datetime.now() + timedelta(days=1), tracking=True)
    nights_count = fields.Integer(string='Số đêm', compute='_compute_duration', store=True)

    @api.onchange('check_in')
    def _onchange_check_in(self):
        if self.check_in:
            self.check_out = self.check_in + timedelta(days=1)

    # Thuê theo giờ
    hour_date = fields.Date(string='Ngày thuê giờ', default=fields.Date.context_today)
    hour_start = fields.Float(string='Giờ bắt đầu', default=14.0)
    hour_end = fields.Float(string='Giờ kết thúc', compute='_compute_hour_end', store=True)
    hours_duration = fields.Integer(string='Số giờ thuê', default=2)

    room_price = fields.Float(string='Đơn giá phòng (VNĐ)', compute='_compute_room_price', readonly=False, store=True, digits=(16, 0))
    line_ids = fields.One2many('hotel.booking.line', 'booking_id', string='Dịch vụ & Minibar (Folio)')

    amount_room = fields.Float(string='Tiền phòng', compute='_compute_totals', store=True, tracking=True, digits=(16, 0))
    amount_services = fields.Float(string='Tiền dịch vụ', compute='_compute_totals', store=True, digits=(16, 0))
    amount_total = fields.Float(string='Tổng cộng', compute='_compute_totals', store=True, tracking=True, digits=(16, 0))
    deposit_amount = fields.Float(string='Tiền đặt cọc', default=0.0, tracking=True, digits=(16, 0))
    amount_residual = fields.Float(string='Còn lại thanh toán', compute='_compute_totals', store=True, digits=(16, 0))

    state = fields.Selection([
        ('draft', 'Dự thảo'),
        ('confirmed', 'Đã xác nhận'),
        ('check_in', 'Đang lưu trú'),
        ('check_out', 'Đã trả phòng'),
        ('invoiced', 'Đã xuất hóa đơn'),
        ('cancel', 'Đã hủy'),
    ], string='Trạng thái', default='draft', tracking=True, required=True)

    invoice_id = fields.Many2one('account.move', string='Hóa đơn khách hàng', readonly=True, copy=False)
    invoice_count = fields.Integer(string='Số hóa đơn', compute='_compute_invoice_count')
    note = fields.Text(string='Ghi chú đặc biệt')

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', _('Mới')) == _('Mới'):
                vals['name'] = self.env['ir.sequence'].next_by_code('hotel.booking') or _('Mới')
        return super().create(vals_list)

    @api.depends('rent_type', 'check_in', 'check_out', 'hours_duration')
    def _compute_duration(self):
        for rec in self:
            if rec.rent_type == 'night' and rec.check_in and rec.check_out:
                diff = rec.check_out - rec.check_in
                nights = max(1, int(round(diff.total_seconds() / 86400.0)))
                rec.nights_count = nights
            else:
                rec.nights_count = 1

    @api.depends('hour_start', 'hours_duration')
    def _compute_hour_end(self):
        for rec in self:
            rec.hour_end = (rec.hour_start or 0.0) + (rec.hours_duration or 0)

    @api.depends('room_id', 'rent_type', 'check_in', 'hour_date')
    def _compute_room_price(self):
        for rec in self:
            if not rec.room_id:
                rec.room_price = 0.0
                continue
            # Kiểm tra giá mùa theo chi nhánh (ưu tiên biểu giá riêng của chi nhánh trước biểu giá dùng chung)
            target_date = rec.check_in.date() if (rec.rent_type == 'night' and rec.check_in) else (rec.hour_date or fields.Date.today())
            rates = self.env['hotel.room.rate'].search([
                ('room_type_id', '=', rec.room_id.room_type_id.id),
                ('company_id', 'in', [False, rec.company_id.id]),
                ('start_date', '<=', target_date),
                ('end_date', '>=', target_date),
                ('active', '=', True)
            ])
            rate = rates.sorted(key=lambda r: 0 if r.company_id else 1)[:1]

            if rec.rent_type == 'night':
                rec.room_price = rate.price_night if rate else rec.room_id.price_night
            else:
                rec.room_price = rate.price_hour if rate else rec.room_id.price_hour

    @api.depends('rent_type', 'room_price', 'nights_count', 'hours_duration', 'line_ids.price_subtotal', 'deposit_amount')
    def _compute_totals(self):
        for rec in self:
            if rec.rent_type == 'night':
                rec.amount_room = (rec.room_price or 0.0) * max(1, rec.nights_count)
            else:
                rec.amount_room = (rec.room_price or 0.0) * max(1, rec.hours_duration)
            rec.amount_services = sum(rec.line_ids.mapped('price_subtotal'))
            rec.amount_total = rec.amount_room + rec.amount_services
            rec.amount_residual = max(0.0, rec.amount_total - (rec.deposit_amount or 0.0))

    def _compute_invoice_count(self):
        for rec in self:
            rec.invoice_count = 1 if rec.invoice_id else 0

    # ==========================================
    # RÀNG BUỘC THỜI GIAN HỢP LỆ
    # ==========================================
    @api.constrains('check_in', 'check_out', 'rent_type', 'hour_start', 'hour_end')
    def _check_valid_times(self):
        for rec in self:
            if rec.check_in and rec.check_out and rec.check_out <= rec.check_in:
                raise ValidationError(_("Ngày giờ trả phòng (%s) phải lớn hơn ngày giờ nhận phòng (%s)!") % (
                    fields.Datetime.to_string(rec.check_out), fields.Datetime.to_string(rec.check_in)
                ))
            if rec.rent_type == 'hour' and rec.hour_start is not False and rec.hour_end is not False:
                if rec.hour_end <= rec.hour_start:
                    raise ValidationError(_("Giờ kết thúc (%.1fh) phải lớn hơn giờ bắt đầu (%.1fh)!") % (
                        rec.hour_end, rec.hour_start
                    ))

    # ==========================================
    # CHỐNG TRÙNG LỊCH ĐẶT PHÒNG
    # ==========================================
    @api.model
    def _get_rent_interval(self, rent_type, check_in, check_out, hour_date, hour_start, hour_end):
        """Quy đổi khoảng lưu trú (theo đêm hoặc theo giờ) về chung múi giờ UTC để đối chiếu chéo."""
        if rent_type == 'night':
            if check_in and check_out:
                return check_in, check_out
            return False, False
        if hour_date and hour_start is not False and hour_end is not False:
            tz_name = self.env.context.get('tz') or self.env.user.tz or 'Asia/Ho_Chi_Minh'
            local_tz = pytz.timezone(tz_name)
            base_dt = datetime.combine(hour_date, time.min)
            start_utc = local_tz.localize(base_dt + timedelta(hours=hour_start)).astimezone(pytz.utc).replace(tzinfo=None)
            end_utc = local_tz.localize(base_dt + timedelta(hours=hour_end)).astimezone(pytz.utc).replace(tzinfo=None)
            return start_utc, end_utc
        return False, False

    @api.constrains('room_id', 'state', 'check_in', 'check_out', 'rent_type', 'hour_date', 'hour_start', 'hour_end')
    def _check_double_booking(self):
        for rec in self:
            if rec.state not in ['confirmed', 'check_in'] or not rec.room_id:
                continue

            rec_start, rec_end = self._get_rent_interval(
                rec.rent_type, rec.check_in, rec.check_out, rec.hour_date, rec.hour_start, rec.hour_end
            )
            if not rec_start or not rec_end:
                continue

            domain = [
                ('id', '!=', rec.id),
                ('room_id', '=', rec.room_id.id),
                ('state', 'in', ['confirmed', 'check_in']),
            ]
            conflicts = self.search(domain)

            for c in conflicts:
                c_start, c_end = self._get_rent_interval(
                    c.rent_type, c.check_in, c.check_out, c.hour_date, c.hour_start, c.hour_end
                )
                if not c_start or not c_end:
                    continue
                if rec_start < c_end and rec_end > c_start:
                    if c.rent_type == 'night':
                        time_desc = _("từ %s đến %s") % (c.check_in, c.check_out)
                    else:
                        time_desc = _("vào ngày %s (từ %.1fh đến %.1fh)") % (c.hour_date, c.hour_start, c.hour_end)
                    raise ValidationError(
                        _("Phòng %s bị trùng lịch với đơn %s (%s)! Vui lòng chọn phòng hoặc khung giờ khác.") % (
                            rec.room_id.name, c.name, time_desc
                        )
                    )

    # ==========================================
    # WORKFLOW ACTIONS
    # ==========================================
    def _log_booking_audit(self, action_type, summary, old_val=False, new_val=False, severity='info'):
        if 'hotel.audit.log' in self.env and not self.env.su:
            for rec in self:
                self.env['hotel.audit.log'].log_event(
                    action_type=action_type,
                    severity=severity,
                    target_model='hotel.booking',
                    target_res_id=rec.id,
                    target_name=rec.name,
                    summary=summary % {'name': rec.name, 'room': rec.room_id.name},
                    old_value=old_val,
                    new_value=new_val,
                    company=rec.company_id,
                )

    def action_confirm(self):
        for rec in self:
            old_state = rec.state
            rec.write({'state': 'confirmed'})
            if rec.room_id.status == 'available':
                rec.room_id.write({'status': 'reserved'})
            rec._log_booking_audit('record_write', "Xác nhận giữ phòng %(name)s (%(room)s)", old_state, 'confirmed')

    def action_check_in(self):
        for rec in self:
            if rec.room_id.status == 'occupied' and rec.room_id.current_guest != rec.partner_id.name:
                raise UserError(_("Phòng %s hiện đang có khách khác lưu trú (%s)!") % (rec.room_id.name, rec.room_id.current_guest))
            if rec.room_id.status == 'cleaning':
                raise UserError(_("Phòng %s đang chờ dọn dẹp, chưa sẵn sàng nhận khách!") % rec.room_id.name)
            if rec.room_id.status in ['maintenance', 'out_of_service']:
                raise UserError(_("Phòng %s đang bảo trì hoặc tạm khóa, không thể nhận phòng!") % rec.room_id.name)
            
            old_state = rec.state
            rec.write({'state': 'check_in'})
            rec.room_id.write({
                'status': 'occupied',
                'current_guest': rec.partner_id.name,
            })
            rec._log_booking_audit('record_write', "Nhận phòng %(name)s (%(room)s)", old_state, 'check_in')

    def action_check_out(self):
        for rec in self:
            old_state = rec.state
            rec.write({'state': 'check_out'})
            # Chuyển phòng sang trạng thái Cần dọn dẹp
            rec.room_id.write({
                'status': 'cleaning',
                'current_guest': False,
            })
            # Tự động thông báo hoặc tạo task buồng phòng (thông qua hook m_hotel_housekeeping)
            if hasattr(self.env['hotel.booking'], '_auto_create_housekeeping_task'):
                rec._auto_create_housekeeping_task()
            rec._log_booking_audit('record_write', "Trả phòng %(name)s (%(room)s)", old_state, 'check_out')

    def action_cancel(self):
        for rec in self:
            prev_state = rec.state
            rec.write({'state': 'cancel'})
            if prev_state == 'check_in' and rec.room_id.status == 'occupied' and rec.room_id.current_guest == rec.partner_id.name:
                rec.room_id.write({'status': 'available', 'current_guest': False})
            elif prev_state == 'confirmed' and rec.room_id.status == 'reserved':
                other_confirmed = self.search_count([
                    ('id', '!=', rec.id),
                    ('room_id', '=', rec.room_id.id),
                    ('state', '=', 'confirmed'),
                ])
                if not other_confirmed:
                    rec.room_id.write({'status': 'available', 'current_guest': False})
            rec._log_booking_audit('record_write', "Hủy đặt phòng %(name)s (%(room)s)", prev_state, 'cancel', severity='warning')

    def unlink(self):
        if 'hotel.audit.log' in self.env and not self.env.su:
            for rec in self:
                self.env['hotel.audit.log'].log_event(
                    action_type='record_unlink',
                    severity='critical',
                    target_model='hotel.booking',
                    target_res_id=rec.id,
                    target_name=rec.name,
                    summary=_("Xóa đơn đặt phòng %s (%s)") % (rec.name, rec.room_id.name),
                    old_value=rec.state,
                    company=rec.company_id,
                )
        return super().unlink()

    def export_data(self, fields_to_export):
        res = super().export_data(fields_to_export)
        if 'hotel.audit.log' in self.env and not self.env.su:
            self.env['hotel.audit.log'].log_event(
                action_type='export',
                severity='warning',
                target_model='hotel.booking',
                target_name=_("Xuất %s đơn đặt phòng") % len(self),
                summary=_("Xuất dữ liệu đặt phòng (%s bản ghi): %s") % (
                    len(self), ", ".join(fields_to_export[:8])
                ),
            )
        return res

    def write(self, vals):
        old_rooms = {rec.id: rec.room_id for rec in self if rec.state == 'check_in'} if 'room_id' in vals else {}
        res = super().write(vals)
        if old_rooms:
            for rec in self:
                old_room = old_rooms.get(rec.id)
                if old_room and rec.room_id != old_room and rec.state == 'check_in':
                    if old_room.status == 'occupied' and old_room.current_guest == rec.partner_id.name:
                        old_room.write({'status': 'cleaning', 'current_guest': False})
                    rec.room_id.write({'status': 'occupied', 'current_guest': rec.partner_id.name})
        return res

    # ==========================================
    # XUẤT HÓA ĐƠN ODOO CHUẨN (ACCOUNT.MOVE)
    # ==========================================
    def action_create_invoice(self):
        self.ensure_one()
        if self.invoice_id:
            return self.action_view_invoice()

        # Nếu đơn đang ở trạng thái Đang lưu trú mà bấm xuất hóa đơn ngay thì tự động tất toán trả phòng trước
        if self.state == 'check_in':
            self.action_check_out()

        # Tạo journal entry invoice (Customer Invoice: out_invoice)
        invoice_vals = {
            'move_type': 'out_invoice',
            'partner_id': self.partner_id.id,
            'company_id': self.company_id.id,
            'currency_id': self.company_id.currency_id.id,
            'invoice_date': fields.Date.today(),
            'hotel_booking_id': self.id,
            'narration': f"Thanh toán đơn đặt phòng {self.name} - Phòng {self.room_id.name}",
            'invoice_line_ids': []
        }

        # Dòng 1: Tiền phòng
        rent_desc = f"Tiền thuê phòng {self.room_id.name} ({self.nights_count} đêm)" if self.rent_type == 'night' else f"Tiền thuê phòng {self.room_id.name} ({self.hours_duration} giờ)"
        qty = self.nights_count if self.rent_type == 'night' else self.hours_duration
        invoice_vals['invoice_line_ids'].append((0, 0, {
            'name': rent_desc,
            'quantity': max(1, qty),
            'price_unit': self.room_price,
        }))

        # Dòng dịch vụ Folio
        for line in self.line_ids:
            invoice_vals['invoice_line_ids'].append((0, 0, {
                'product_id': line.product_id.id if line.product_id else False,
                'name': line.name or (line.product_id.name if line.product_id else 'Dịch vụ phụ trợ'),
                'quantity': line.quantity,
                'price_unit': line.price_unit,
            }))

        # Dòng khấu trừ tiền đặt cọc (nếu khách đã nộp cọc trước)
        if self.deposit_amount > 0 and self.amount_total > 0:
            deduct_amount = min(self.deposit_amount, self.amount_total)
            invoice_vals['invoice_line_ids'].append((0, 0, {
                'name': f"Khấu trừ tiền đặt cọc đã thu trước ({self.name})",
                'quantity': 1,
                'price_unit': -deduct_amount,
            }))

        move = self.env['account.move'].create(invoice_vals)
        self.invoice_id = move.id
        self.state = 'invoiced'
        return self.action_view_invoice()

    def action_view_invoice(self):
        self.ensure_one()
        return {
            'name': _('Hóa Đơn Khách Hàng'),
            'type': 'ir.actions.act_window',
            'res_model': 'account.move',
            'view_mode': 'form',
            'res_id': self.invoice_id.id,
            'target': 'current',
        }


class HotelBookingLine(models.Model):
    _name = 'hotel.booking.line'
    _description = 'Chi Tiết Dịch Vụ Folio Đặt Phòng'

    booking_id = fields.Many2one('hotel.booking', string='Đơn đặt phòng', required=True, ondelete='cascade')
    product_id = fields.Many2one('product.product', string='Dịch vụ / Hàng tiêu dùng',
                                 domain="['|', ('is_hotel_service', '=', True), ('is_hotel_minibar', '=', True)]")
    name = fields.Char(string='Diễn giải', required=True)
    quantity = fields.Float(string='Số lượng', default=1.0, required=True)
    price_unit = fields.Float(string='Đơn giá (VNĐ)', required=True, digits=(16, 0))
    price_subtotal = fields.Float(string='Thành tiền', compute='_compute_subtotal', store=True, digits=(16, 0))

    @api.onchange('product_id', 'quantity')
    def _onchange_product_id(self):
        if self.product_id:
            self.name = self.product_id.name
            self.price_unit = self.product_id.lst_price

            # Kiểm tra số lượng tồn kho khả dụng đối với đồ Minibar
            if self.product_id.is_hotel_minibar and self.quantity > 0:
                available_qty = getattr(self.product_id, 'qty_available', 0.0)
                if available_qty < self.quantity:
                    return {
                        'warning': {
                            'title': _('Cảnh Báo Tồn Kho Minibar'),
                            'message': _(
                                "Mặt hàng '%(product)s' trong kho hiện chỉ còn %(qty)s sản phẩm (yêu cầu: %(req)s).\n\n"
                                "👉 Vui lòng thông báo cho khách hàng để đổi sang mặt hàng khác hoặc liên hệ bộ phận Kho bổ sung trước khi phục vụ!"
                            ) % {
                                'product': self.product_id.name,
                                'qty': int(available_qty),
                                'req': int(self.quantity)
                            }
                        }
                    }

    @api.depends('quantity', 'price_unit')
    def _compute_subtotal(self):
        for rec in self:
            rec.price_subtotal = (rec.quantity or 0.0) * (rec.price_unit or 0.0)
