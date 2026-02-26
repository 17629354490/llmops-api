from typing import Any
from flask import jsonify
from dataclasses import field, dataclass
from .http_code import HttpCode

@dataclass
class Response:
    """"基础响应格式"""
    code: HttpCode = HttpCode.SUCCESS
    message: str = ""
    data: Any = field(default_factory=dict)

def json(data: Response = None):
    """"基础的响应接口"""
    return jsonify(data), 200

def success_json(data: Any = None):
    """"成功响应接口"""
    return json(Response(data=data))

def fail_json(data: Any = None):
    """"失败响应接口"""
    return json(Response(code=HttpCode.FAIL, message="", data=data))

def validation_error_json(errors: dict = None):
    """"参数验证失败响应接口"""
    first_key = next(iter(errors))
    if first_key is not None:
        message = errors.get(first_key)[0]
    else:
        message = ""
    return json(Response(code=HttpCode.VAIDATION_ERROR, message=message, data=errors))

def messages(code: HttpCode = None, message: str = ""):
    """"基础的消息响应"""
    return json(Response(code=code, message=message))

def success_message(message: str = ""):
    """"基础的消息响应"""
    return messages(code=HttpCode.SUCCESS, message=message)

def fail_message(message: str = ""):
    """"基础的消息响应"""
    return messages(code=HttpCode.FAIL, message=message)

def validation_error_message(message: str = ""):
    """"参数验证失败的消息响应"""
    return messages(code=HttpCode.VAIDATION_ERROR, message=message)

def unauthorized_message(message: str = ""):
    """"未授权消息响应"""
    return messages(code=HttpCode.UNAUTHORIZED, message=message)

def forbidden_message(message: str = ""):
    """"禁止访问的消息响应"""
    return messages(code=HttpCode.FORBIDDEN, message=message)

def not_found_message(message: str = ""):
    """"未找到的消息响应"""
    return messages(code=HttpCode.NOT_FOUND, message=message)