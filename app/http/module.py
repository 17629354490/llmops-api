from injector import Module, Binder
from pkg.sqlalchemy import SQLAlchemy
from internal.extension.dabase_extension import db
from flask_migrate import Migrate
from internal.extension.migrate_extension import migrate

class ExtensionModule(Module):
    """扩展模块的依赖注入"""
    def configure(self, binder: Binder) -> None:
        binder.bind(SQLAlchemy, to=db)
        binder.bind(Migrate, to=migrate)