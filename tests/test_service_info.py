"""服务基本信息接口自动化测试。"""

from fastapi import status
from fastapi.testclient import TestClient

from app.core.constants import (
    APP_TITLE,
    APP_VERSION,
    ROOT_PATH,
    SERVICE_STATUS_RUNNING,
)
from app.main import app

# 保存测试客户端实例，复用同一个应用实例发起请求，避免重复初始化应用。
client = TestClient(app)


def test_get_service_info_returns_service_metadata() -> None:
    """请求根接口时应返回 HTTP 200 和约定的服务基本信息。"""
    response = client.get(ROOT_PATH)

    assert response.status_code == status.HTTP_200_OK
    assert response.json() == {
        "name": APP_TITLE,
        "version": APP_VERSION,
        "status": SERVICE_STATUS_RUNNING,
    }
