# Copyright (c) 2025, kerolles and contributors
# For license information, please see license.txt

import frappe


def execute(filters=None):
	columns, data = get_columns(), get_data(filters)
	if filters:
		data = [row for row in data if row.get("docname") == filters.get("driver_name")]
	return columns, data


def get_data(filters=None):
	data = []
	# Fetch all drivers
	drivers = frappe.get_all("Custom Driver", fields=["name", "driver_name", "driver_id", "license_number"])
	for driver in drivers:
		# Fetch authorized vehicles for each driver
		authorized_vehicles = frappe.get_all(
			"Custom Authorized Vehicles",
			filters={
				"parent": driver.name,
				"parentfield": "authorized_vehicles",
				"parenttype": "Custom Driver",
			},
			fields=["vehicle"],
		)
		vehicle_list = [
			f"<span class='badge badge-light'>{vehicle.vehicle} </span>" for vehicle in authorized_vehicles
		]
		data.append(
			{
				"docname": driver.name,
				"driver_id": driver.driver_id,
				"driver_name": driver.driver_name,
				"license_number": driver.license_number,
				"authorized_vehicles": (", ".join(vehicle_list) if vehicle_list else "None"),
			}
		)

	return data


def get_columns(filters=None):
	return [
		{
			"fieldname": "docname",
			"label": "Document Name",
			"fieldtype": "Link",
			"options": "Custom Driver",
			"width": 150,
		},
		{
			"fieldname": "driver_id",
			"label": "Driver ID",
			"fieldtype": "Data",
			"width": 100,
		},
		{
			"fieldname": "driver_name",
			"label": "Driver Name",
			"fieldtype": "Data",
			"width": 200,
		},
		{
			"fieldname": "license_number",
			"label": "License Number",
			"fieldtype": "Data",
			"width": 150,
		},
		{
			"fieldname": "authorized_vehicles",
			"label": "Authorized Vehicles",
			"fieldtype": "Data",
			"width": 300,
		},
	]
