// Copyright (c) 2026, JP and contributors
// For license information, please see license.txt

// frappe.query_reports["Custom Packing Script Report"] = {
// 	"filters": [

// 	]
// };


frappe.query_reports["Custom Packing List Report"] = {
    filters: [
        {
            fieldname: "delivery_note",
            label: "Delivery Note",
            fieldtype: "Link",
            options: "Delivery Note"
        },
        {
            fieldname: "customer_name",
            label: "Customer Name",
            fieldtype: "Data"
        },
        {
            fieldname: "docstatus",
            label: "Document Status",
            fieldtype: "Select",
            options: "\nDraft\nSubmitted",
            default: "Submitted"
        }
    ]
};
