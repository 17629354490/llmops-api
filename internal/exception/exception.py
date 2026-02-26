from pkg.response import HttpCode
from typing import Any
from dataclasses import field

class CustomException(Exception):
    """"基础自定义异常信息"""
    code: HttpCode = HttpCode.FAIL
    message: str = ""
    data: Any = field(default_factory=dict)

    def __init__(self, message: str = None, data: Any = None):
        super().__init__()
        self.message = message
        self.data = data

class FailException(CustomException):
    """"失败异常"""
    pass

class NotFoundException(CustomException):
    """"未找到异常"""
    code: HttpCode = HttpCode.NOT_FOUND

class UnauthorizedException(CustomException):
    """"未授权异常"""
    code: HttpCode = HttpCode.UNAUTHORIZED

class ForbiddenException(CustomException):
    """"权限不足异常"""
    code: HttpCode = HttpCode.FORBIDDEN

class ValidationException(CustomException):
    """"参数验证异常"""
    code: HttpCode = HttpCode.VAIDATION_ERROR

