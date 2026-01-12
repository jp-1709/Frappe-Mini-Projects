# Copyright (c) 2026, JP and contributors
# For license information, please see license.txt

# import frappe


# def execute(filters=None):
# 	columns, data = [], []
# 	return columns, data

import frappe

def execute(filters=None):
    if not filters:
        filters = {}

    columns = get_columns()
    data = get_data(filters)

    return columns, data


def get_columns():
    return [
       
        {
            "label": "Delivery Note",
            "fieldname": "delivery_note",
            "fieldtype": "Link",
            "options": "Delivery Note",
            "width": 200
        },
        {
            "label": "Customer",
            "fieldname": "customer_name",
            "fieldtype": "Data",
            "width": 220
        },
        {
            "label": "Status",
            "fieldname": "status",
            "fieldtype": "Data",
            "width": 160
        }
    ]

def get_data(filters):
    records = frappe.get_all(
        "Custom Packing List",
        fields=[
            "name",
            "delivery_note",
            "customer_name",
            "docstatus"
        ],
        order_by="modified desc"
    )

    data = []

    for row in records:
        data.append({
            "name": row.name,
            "delivery_note": row.delivery_note,
            "customer_name": row.customer_name,
            "status": "Submitted" if row.docstatus == 1 else "Draft",
			
        })

    return data
