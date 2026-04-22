from odoo import http
from odoo.http import request
import json
from datetime import datetime



class SalesOrders(http.Controller):

    @http.route("/api/v1/salesorders", methods=["POST"], type="http", csrf=False, auth="public")

    def salesOrder(self, **kwargs):
        """"""
        try:
            data = json.loads(request.httprequest.data)
        except Exception:
            data = {}

        getCustomerName = data.get("name")
        
        # This returns an Odoo Recordset, not raw data!

        def getCustomerId(name):
            """"""
            findCustomer = request.env["res.partner"].sudo().search([("name","=",getCustomerName)], limit=1)
            
            if findCustomer.id:
                return {"user_id" : findCustomer.id , "company_id" : findCustomer.company_id.id}
            else:
                newCustmer =  request.env["res.partner"].sudo().create({
                    "name" : name,
                 "is_company" : False
                })
                return {"user_id" : newCustmer.id, "company_id" : newCustmer.company_id.id}
        customerId = getCustomerId(getCustomerName)
        newSaleOrder = request.env["sale.order"].sudo().create({
            "partner_id": customerId["user_id"]
        })
        if(newSaleOrder):
            print("Successfully Create New order")
                    
        return request.make_response(json.dumps({
                "status": 200,
                "message": "Data Sent Successfully",
                "received": data,
            }), headers=[('Content-Type', 'application/json')])