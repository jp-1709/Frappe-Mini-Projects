# Copyright (c) 2026, JP and contributors
# For license information, please see license.txt

# import frappe
# from frappe.model.document import Document


# class CustomPackingslip(Document):



import frappe
from frappe.model.document import Document

class CustomPackingSlip(Document):
    
    @frappe.whitelist()
    def get_delivery_notes(self, delivery_note):
        
        self.get_item_details()
        
        # return frappe.db.get_value{
		# 	"Delivery Note",
		# 	delivery_note,
		# 	"customer",
		# 	as_dict=True
        # }

    def get_item_details(self):
        
        # Fetch relevant fields from the Delivery Note Item table
        delivery_note_items = frappe.db.get_all(
            "Delivery Note Item", 
            filters={"parent": self.delivery_note}, 
            fields=["item_code", "item_name", "qty"]
        )

        for item in delivery_note_items:
            self.append("items", {
                "item_code": item.item_code,
                "item_name": item.item_name,
                "quantity": item.qty
            })