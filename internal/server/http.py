import os
from flask import Flask
from flask_migrate import Migrate
from internal.router import Router
from config import Config
from internal.exception import CustomException
from pkg.response import json, Response, HttpCode
from pkg.sqlalchemy import SQLAlchemy
from internal.model import App

class Http(Flask):

    def __init__(
            self, 
            *args, 
            conf: Config, 
            db: SQLAlchemy, 
            migrate: Migrate,
            router: Router, 
            **kwargs
    ):
        super().__init__(*args, **kwargs)
        # 加载配置  
        self.config.from_object(conf)
        # 注册绑定异常错误处理
        self.register_error_handler(Exception, self._register_error_handler)
        # 数据库
        db.init_app(self)
        # 数据迁移
        migrate.init_app(self, db, directory="internal/migration")
        # 创建数据库
        # with self.app_context():
        #     _ = App()
        #     db.create_all()
        # 注册应用路由
        router.register_router(self)
    
    def _register_error_handler(self, error: Exception):
        if (isinstance(error, CustomException)):
            return json(Response(
                code=error.code, 
                message=error.message,
                data=error.data if error.data is not None else {},
            ))
        if self.debug or os.getenv("FLASK_ENV") == "development":
            raise error
        else:
            return json(Response(code=HttpCode.FAIL, message=str(error),))