"""健康检查接口自动化测试。"""

from fastapi import status
from fastapi.testclient import TestClient

from app.core.constants import API_V1_PREFIX, HEALTH_PATH, SERVICE_STATUS_OK
from app.main import app

# 保存健康检查接口的完整访问路径，由版本前缀和相对路径拼接得到。
HEALTH_ENDPOINT = f"{API_V1_PREFIX}{HEALTH_PATH}"

# 保存测试客户端实例，复用同一个应用实例发起请求，避免重复初始化应用。
client = TestClient(app)


def test_get_health_returns_ok_status() -> None:
    """请求健康检查接口时应返回 HTTP 200 和 ok 状态。"""
    response = client.get(HEALTH_ENDPOINT)

    assert response.status_code == status.HTTP_200_OK
    assert response.json() == {"status": SERVICE_STATUS_OK}


def test_health_endpoint_registered_in_openapi() -> None:
    """健康检查接口应在 OpenAPI 规范中定义。"""
    response = client.get("/openapi.json")

    assert response.status_code == status.HTTP_200_OK
    assert HEALTH_ENDPOINT in response.json()["paths"]