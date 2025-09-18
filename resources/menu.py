# resources/menu.py
from flask_restx import Namespace, Resource
from store import menu

ns = Namespace('menu', description='Menu operations')

@ns.route('')
class Menu(Resource):
    def get(self):
        """
        Return the current menu (public).
        """
        return menu
