# app.py
from flask import Flask
from flask_restx import Api
from resources.menu import ns as menu_ns
from resources.orders import ns as orders_ns

# Tell Swagger that we have an Authorization header (Hawk). Swagger doesn't generate Hawk,
# it only lets users paste the Authorization header string.
authorizations = {
    'hawkAuth': {
        'type': 'apiKey',
        'in': 'header',
        'name': 'Authorization',
        'description': 'Hawk auth header. Generate with client and paste here, eg: Hawk id="user123", ts="...", nonce="...", mac="..."'
    }
}

app = Flask(__name__)
api = Api(
    app,
    version='1.0',
    title='Restaurant API (Hawk auth demo)',
    description='Demo API using Hawk authentication for protected endpoints',
    authorizations=authorizations,
    security=[]  # not required globally; we mark secure endpoints individually
)

# Register namespaces
api.add_namespace(menu_ns, path='/menu')
api.add_namespace(orders_ns)

if __name__ == '__main__':
    # runs on port 8000 so it matches your previous tests
    app.run(port=8000, debug=True)
