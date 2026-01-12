# Copyright (c) 2026, JP and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class CustomPackingList(Document):
	
	# @frappe.whitelist()
    # def get_delivery_notes(self):
        
    #     self.get_item_details()
        
    #     return frappe.db.get_value{
	# 		"Delivery Note",
	# 		delivery_note,
	# 		"customer",
	# 		as_dict=True
    #     }

	# @frappe.whitelist()
	# def get_item_details(self):
		
	# 	self.set("items_table", [])  
		
	# 	delivery_note_items = frappe.db.get_all(
	# 		"Delivery Note Item", 
	# 		filters={"parent": self.delivery_note}, 
	# 		fields=["item_code", "item_name", "qty"]
	# 	)
		
	# 	for item in delivery_note_items:
	# 		self.append("items_table", {
	# 			"item_code": item.item_code,
	# 			"item_name": item.item_name,
	# 			"qty": item.qty
	# 		})
		
	# 	return {"status": "success", "items_count": len(delivery_note_items)}


   def before_save(self):
    if not self.delivery_note:
        return

    delivery_note = frappe.get_doc("Delivery Note", self.delivery_note)
    frappe.msgprint(f"Delivery Note Customer: {delivery_note}")

#    def on_submit(self):
#     dox = frappe.new_doc("Duplicate Packing List")

#     dox.delivery_note = self.delivery_note
#     dox.customer_name = self.customer_name
#     dox.from_case_no = self.from_case_no

#     for item in self.items:
#         dox.append("items", {
#             "item_code": item.item_code,
#             "item_name": item.item_name,
#             "qty": item.qty
#         })

#     dox.custom_packing_list = self.name
#     dox.insert()
#     dox.submit()

#     frappe.msgprint("Duplicate Packing Slip Created Successfully")

# def on_submit(self):
#     dox = frappe.new_doc("Duplicate Packing List")

#     dox.delivery_note = self.delivery_note
#     dox.customer_name = self.customer_name
#     dox.from_case_no = self.from_case_no

#     # if not self.packing_list_items:
#     #     frappe.throw("No items found in Custom Packing List")

#     for item in self.items1:
#         dox.append("items1", {
#             "item_code": item.item_code,
#             "item_name": item.item_name,
#             "qty": item.qty
#         })
#     dox.insert()
#     dox.custom_packing_list = self.name
   
#     dox.submit()

#     frappe.msgprint("Duplicate Packing Slip Created Successfully")

