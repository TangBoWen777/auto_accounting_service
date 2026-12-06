# -*- coding: UTF-8 -*-
# @Project : auto_accounting_service
# @File : router.py
# @Author : tangbowen@canway.net
# @Date : 2026/11/10 16:54
"""业务接口总路由，按业务模块聚合各子路由。"""

from fastapi import APIRouter

from app.api.routes.health import router as health_router

api_router = APIRouter()
api_router.include_router(health_router)
