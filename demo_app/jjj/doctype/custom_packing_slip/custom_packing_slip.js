frappe.ui.form.on("Custom Packing Slip", {

	refresh: function (frm) {
        console.log("agdshdh")
		// Delivery Note: show only submitted
		frm.set_query("delivery_note", function () {
			return {
				filters: {
					docstatus: 1
				}
			};
		});

		// Item Code: only stock items
		// frm.set_query("item_code", "items", function (doc, cdt, cdn) {
		// 	return {
		// 		filters: {
		// 			is_stock_item: 1
		// 		}
		// 	};
		// });
	},

	delivery_note: function (frm) {

		// if (!frm.doc.delivery_note) {
		// 	frm.set_value("customer_name", "");
		// 	return;
		// }

		frappe.call({
			method: "get_delivery_notes",
			doc: frm.doc,
			// args: {
			// 	delivery_note: frm.doc.delivery_note
			// },
			// callback: function (r) {
			// 	if (r.message) {
			// 		frm.set_value("customer_name", r.message.customer);
			// 	}
			// }
		});
	}
});
