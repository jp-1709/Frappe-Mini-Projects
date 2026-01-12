// Copyright (c) 2026, JP and contributors
// For license information, please see license.txt

// frappe.ui.form.on("Custom Packing List", {
// 	refresh(frm) {
// 		// console.log("Custom Packing List loaded");
//         frm.set_query("delivery_note", function () {
// 			return {
// 				filters: {
// 					docstatus: 1
// 				}
// 			};
// 		});

// 	},
//     get_data: function (frm) {
// 		if (!frm.doc.delivery_note) {
// 			frappe.msgprint("Please select a Delivery Note first");
// 			return;
// 		}

// 		frappe.call({
// 			method: "get_item_details",
// 			doc: frm.doc,
// 			callback: function (r) {
// 				if (r.message) {
// 					frm.refresh_fields();
// 					frappe.show_alert({ message: "Item details fetched successfully", indicator: 'green' });
// 				}
// 			}
// 		});
// 	}
// });

