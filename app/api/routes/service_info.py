# -*- coding: UTF-8 -*-
# @Project : auto_accounting_service
# @File : service_info.py
# @Author : tangbowen@canway.net
# @Date : 2026/11/10 16:42
"""服务基本信息接口，返回应用元信息，用于确认服务是否正常启动。"""

from fastapi import APIRouter, status

from app.core.constants import (
    APP_TITLE,
    APP_VERSION,
    SERVICE_STATUS_RUNNING,
    ROOT_PATH,
)

from app.schemas.service_info import ServiceInfoResponse

router = APIRouter(tags=["系统状态"])


@router.get(
    ROOT_PATH,
    response_model=ServiceInfoResponse,
    status_code=status.HTTP_200_OK, summary="获取服务基本信息",
)
async def get_service_info() -> ServiceInfoResponse:
    """返回自动记账后端的基本服务信息。
    :returns: ServiceInfoResponse
    """

    return ServiceInfoResponse(
        name=APP_TITLE,
        version=APP_VERSION,
        status=SERVICE_STATUS_RUNNING,
    )
