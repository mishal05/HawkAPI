# resources/orders.py
from flask_restx import Namespace, Resource, fields
from flask import request
from store import orders
from auth import hawk_required

ns = Namespace('order', description='Order operations', path='/order')

order_model = ns.model('Order', {
    'item': fields.String(required=True, description='Item name'),
    'quantity': fields.Integer(required=False, default=1, description='Quantity')
})

@ns.route('')
class OrderCreate(Resource):
    @ns.doc(security='hawkAuth')
    @ns.expect(order_model, validate=True)
    @hawk_required
    def post(self):
        """
        Place an order (protected). Client must supply Hawk Authorization header.
        """
        data = request.json
        order_id = str(len(orders) + 1)
        orders[order_id] = data
        return {"message": "Order placed!"}, 200

@ns.route('/<string:id>')
@ns.param('id', 'Order ID')
class Order(Resource):
    @ns.doc(security='hawkAuth')
    @hawk_required
    def delete(self, id):
        """
        Cancel an order by ID (protected).
        """
        if id in orders:
            deleted = orders.pop(id)
            return {"message": "Order cancelled", "order": deleted}
        return {"error": "Order not found"}, 404
