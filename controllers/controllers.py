from odoo import http
from odoo.http import request
import json

value= "abcd"

class CustomSaleOrder(http.Controller):
    @http.route("/api/saleorder", type="http", methods=["GET"], auth="public", csrf=False, cors="*")

    def saleApi(self, **kwargs):
        headers = request.httprequest.headers
        x_api_value = headers.get("x-Api-Key")
        if(value == x_api_value):
            return request.make_response(json.dumps({
            "status": 200,
            "message": "Hello World! This is a simple GET request API.",
            "data": "Data received successfully from Odoo Backend."
        }), headers=[('Content-Type', 'application/json')])
        else:
            return request.make_response(json.dumps({
                "status" : "false",
                "message" : "Header Not Found"
            }))

    




