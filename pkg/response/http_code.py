from enum import Enum

class HttpCode(str, Enum):
    """"HTTP status codes for API responses."""
    # 成功
    SUCCESS = "success"
    # 失败
    FAIL = "fail"
    # 未找到
    NOT_FOUND = "not_found"
    # 未授权
    UNAUTHORIZED = "unauthorized"
    # 无权限
    FORBIDDEN = "forbidden"
    # 参数验证错误
    VAIDATION_ERROR = "validation_error"