from pkg.sqlalchemy import SQLAlchemy
from injector import inject
from dataclasses import dataclass
from internal.model import App
import uuid

@inject
@dataclass
class AppService:
    """应用服务"""

    db: SQLAlchemy

    def create_app(self) -> App:
        """创建应用"""
        with self.db.auto_commit():
            app = App(name = "测试机器人", account_id = uuid.uuid4(), icon = "", description = "这是一个简单的聊天机器人")
            self.db.session.add(app)
        return app

    def get_app(self, id: uuid.UUID) -> App:
        """获取应用"""
        app = self.db.session.query(App).get(id)
        return app
    
    def update_app(self, id: uuid.UUID) -> App:
        """更新应用"""
        with self.db.auto_commit():
            app = self.get_app(id)
            app.name = "慕课聊天机器人"
        return app
    
    def delete_app(self, id: uuid.UUID) -> App:
        """"删除应用"""
        with self.db.auto_commit():
            app = self.get_app(id)
            self.db.session.delete(app)
        return app