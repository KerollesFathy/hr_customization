// Copyright (c) 2025, kerolles and contributors
// For license information, please see license.txt

frappe.query_reports["Drivers and Authorized Vehicles"] = {
	filters: [
		{
			fieldname: "driver_name",
			label: __("Driver Name"),
			fieldtype: "Link",
			options: "Custom Driver",
		},
	],
};
