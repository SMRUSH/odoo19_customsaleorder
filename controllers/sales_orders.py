from odoo import http
from odoo.http import request
import json
from datetime import datetime
import base64



class SalesOrders(http.Controller):

    @http.route("/api/v1/salesorders", methods=["POST"], type="http", csrf=False, auth="public")

    def salesOrder(self, **kwargs):
        """"""
        try:
            data = json.loads(request.httprequest.data)
        except Exception:
            data = {}

        # getCustomerName = data.get("name")
        # products = data.get("products")
        getCustomerName = request.params.get("name")
        products = json.loads(request.params.get("products", "[]"))
        file = request.httprequest.files.get("file")

        file_name = False
        file_data = False
        file_url = False

        if file:
            file_name = file.filename
            file_data = base64.b64encode(file.read())
        
        print(file_name, "&", file_data)
        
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
        def getProductData(product_id):
            """"""
            findProduct = request.env["product.template"].sudo().search([("id", "=",product_id)])
            return {"product_name" : findProduct.name, "product_id" :  findProduct.id , "product_uom_id" : findProduct.uom_id.id, "price_unit"  : findProduct.list_price}

        for p in products:
            productData = getProductData(p["product_id"])
            createProductLine = request.env['sale.order.line'].sudo().create({
            "order_id" : newSaleOrder.id,
            "product_id" : productData["product_id"],
            "product_uom_qty"  : p["product_qty"],
            "name" : productData["product_name"],
            "product_uom_id" : productData["product_uom_id"],
            "price_unit" : productData["price_unit"],
            })
            print("Recorder added Done", productData)

        if newSaleOrder:
            newSaleOrder.sudo().action_confirm()
            attachment = request.env["ir.attachment"].sudo().create({
            "name": file_name,
            "type": "binary",
            "datas": file_data,
            "res_model": "sale.order",
            "res_id": newSaleOrder.id,
            "mimetype": "application/pdf"
            })
            file_url = "/web/content/%s?download=true" % attachment.id
            if attachment :
                print("File Successfully")
            print("Order Confirm Successfully")
                    
        return request.make_response(json.dumps({
                "status": 200,
                "message": "Data Sent Successfully",
                "received": data,
                "file_url": file_url,
            }), headers=[('Content-Type', 'application/json')])