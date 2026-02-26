from dataclasses import dataclass
from injector import inject
from flask import Flask, Blueprint
from internal.handler import AppHandler

@inject
@dataclass
class Router:
    """注册路由"""

    app_handler: AppHandler

    def register_router(self, app: Flask):
        # 1、创建蓝图
        bp = Blueprint('app', __name__, url_prefix='')

        # 2、将url与对应的控制器方法做绑定
        bp.add_url_rule('/ping', view_func=self.app_handler.ping)
        bp.add_url_rule('/apps/<uuid:app_id>/debug', methods=['POST'], view_func=self.app_handler.debug)
        bp.add_url_rule('/app', methods=['POST'], view_func=self.app_handler.create_app)
        bp.add_url_rule('/app/<uuid:id>', view_func=self.app_handler.get_app)
        bp.add_url_rule('/app/<uuid:id>', methods=['POST'], view_func=self.app_handler.update_app)
        bp.add_url_rule('/app/<uuid:id>/delete', methods=['POST'], view_func=self.app_handler.delete_app)
        # 3、将蓝图注册到app中
        app.register_blueprint(bp)
