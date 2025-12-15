# Copyright (c) 2025, Pierre and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

# Recupere la liste des univers des catalogues actifs
class Catalogue(Document):
	@frappe.whitelist()
	def get_univers_list(self):
		return frappe.get_all("Catalogue", 
			filters={
				"parent_catalogue": self.name,
				"level": "Univers",
				"active": 1
			}, 
			fields=["name", "title"]
		)

	# Recupere la liste des elements des catalogues actifs
	@frappe.whitelist()
	def get_children(self, parent=None):
		filters = {"active": 1}
		if parent:
			filters["parent_catalogue"] = parent
		else:
			filters["parent_catalogue"] = ""
		
		elements = frappe.get_list("Catalogue", fields=["name", "title", "level", "active"], filters=filters, order_by="title asc")
		
		for el in elements:
			el.expandable = 1 if el.level == 'Catalogue' else 0			
		return elements
