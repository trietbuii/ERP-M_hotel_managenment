# -*- coding: utf-8 -*-
from odoo.tests.common import TransactionCase
from odoo.exceptions import ValidationError

class TestHotelInventory(TransactionCase):

    def setUp(self):
        super().setUp()
        self.room_type = self.env['hotel.room.type'].create({
            'name': 'Inventory Test Room Type',
            'code': 'ITR',
        })
        self.room = self.env['hotel.room'].create({
            'name': 'P.777',
            'floor': 'Tầng 7',
            'room_type_id': self.room_type.id,
            'status': 'available',
        })
        self.supply = self.env['product.product'].create({
            'name': 'Dầu gội mini cao cấp',
            'is_hotel_supply': True,
            'type': 'consu',
        })
        self.norm = self.env['hotel.supply.norm'].create({
            'room_type_id': self.room_type.id,
            'product_id': self.supply.id,
            'quantity': 3.0,
            'task_type': 'all',
        })

    def test_01_auto_supply_consumption(self):
        """TC: Hoàn thành dọn phòng tự động tiêu hao vật tư theo định mức"""
        task = self.env['hotel.housekeeping.task'].create({
            'room_id': self.room.id,
            'task_type': 'checkout_clean',
            'state': 'pending',
        })
        task.action_start()
        task.action_complete()
        self.assertEqual(task.state, 'done')

        consumed = self.env['hotel.task.supply.consumed'].search([('task_id', '=', task.id)])
        self.assertEqual(len(consumed), 1)
        self.assertEqual(consumed.product_id.id, self.supply.id)
        self.assertEqual(consumed.quantity, 3.0)

    def test_02_company_scoped_norm(self):
        """TC: Chỉ trừ định mức đúng chi nhánh của phòng, không lấy nhầm định mức chi nhánh khác"""
        other_company = self.env['res.company'].create({'name': 'Chi Nhánh Test Khác'})
        other_supply = self.env['product.product'].create({
            'name': 'Khăn riêng CN2',
            'is_hotel_supply': True,
            'type': 'consu',
        })
        self.env['hotel.supply.norm'].create({
            'room_type_id': self.room_type.id,
            'company_id': other_company.id,
            'product_id': other_supply.id,
            'quantity': 5.0,
            'task_type': 'all',
        })
        task = self.env['hotel.housekeeping.task'].create({
            'room_id': self.room.id,
            'task_type': 'checkout_clean',
            'state': 'pending',
        })
        task.action_start()
        task.action_complete()
        consumed = self.env['hotel.task.supply.consumed'].search([('task_id', '=', task.id)])
        self.assertEqual(consumed.mapped('product_id').ids, [self.supply.id])

    def test_03_prevent_duplicate_supply_norm(self):
        """TC: Chặn tạo trùng định mức cùng hạng phòng, vật tư, loại dọn và cơ sở"""
        with self.assertRaises(ValidationError):
            self.env['hotel.supply.norm'].create({
                'room_type_id': self.room_type.id,
                'product_id': self.supply.id,
                'quantity': 5.0,
                'task_type': 'all',
                'company_id': self.norm.company_id.id if self.norm.company_id else False,
            })

    def test_04_positive_quantity_constraint(self):
        """TC: Chặn nhập số lượng định mức <= 0"""
        with self.assertRaises(ValidationError):
            self.norm.write({'quantity': 0.0})
