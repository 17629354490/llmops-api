from dataclasses import dataclass
import os
import uuid
import dotenv
from flask import request, jsonify
from injector import inject
from openai import OpenAI
from internal.schema.app_schema import CompletionReq
from pkg.response import success_json, validation_error_json, success_message
from internal.exception import FailException
from internal.service import AppService
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser

dotenv.load_dotenv()  # 添加这行确保环境变量在此模块中可用

@inject
@dataclass
class AppHandler:
    """应用控制器"""

    app_service: AppService

    def create_app(self):
        """"创建应用"""
        app = self.app_service.create_app()
        return success_message(f"创建成功，应用ID为：{app.id}")

    def get_app(self, id: uuid.UUID):
        """获取应用"""
        app = self.app_service.get_app(id)
        return success_message(f"获取成功，应用名称是为：{app.name}")
    
    def update_app(self, id: uuid.UUID):
        """更新应用"""
        app = self.app_service.update_app(id)
        return success_message(f"更新成功，应用名称是为：{app.name}")
    
    def delete_app(self, id: uuid.UUID):
        """删除应用"""
        app = self.app_service.delete_app(id)
        return success_message(f"删除成功，应用名称是为：{app.name}")

    def ping(self):
        #return {"ping": "pong"}
        raise FailException("测试异常")
    
    def debug(self, app_id: uuid.UUID):
        """"聊天接口"""
        # 验证参数
        req = CompletionReq()
        if not req.validate():  
            return validation_error_json(errors=req.errors)
        # 调用LLM
        prompt = ChatPromptTemplate.from_template("{query}")
        llm = ChatOpenAI(model="GLM-4.7")
        parser = StrOutputParser()
        # 构建链
        chain = prompt | llm | parser
        content = chain.invoke({"query": req.query.data})
        return success_json(data={"content": content})