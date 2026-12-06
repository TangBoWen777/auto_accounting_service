# -*- coding: UTF-8 -*-
# @Project : auto_accounting_service
# @File : health.py
# @Author : tangbowen@canway.net
# @Date : 2026/11/10 16:45


from fastapi import APIRouter, status
from app.schemas.health import HealthResponse
from app.core.constants import HEALTH_PATH, SERVICE_STATUS_OK
router = APIRouter(tags=["系统状态"])


@router.get(
    HEALTH_PATH,
    response_model=HealthResponse,
    status_code=status.HTTP_200_OK,
    summary="健康检查",
)
async def health():
    """
    
    :returns: 
        HealthResponse
    """""

    return HealthResponse(status=SERVICE_STATUS_OK)

