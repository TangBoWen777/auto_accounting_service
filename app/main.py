"""FastAPI 应用入口，负责创建后端应用并注册各层路由。"""

from fastapi import FastAPI

from app.api.router import api_router
from app.api.root_router import root_router
from app.core.constants import (
    API_V1_PREFIX,
    APP_DESCRIPTION,
    APP_TITLE,
    APP_VERSION,
)

# 保存供 Uvicorn 加载的 FastAPI 应用实例。
app = FastAPI(
    title=APP_TITLE,
    description=APP_DESCRIPTION,
    version=APP_VERSION,
)

# 注册不带版本前缀的根路由，服务信息接口固定挂在根路径。
app.include_router(root_router)

# 注册带版本前缀的业务路由，后续接口升级时新增前缀而不是破坏旧接口。
app.include_router(api_router, prefix=API_V1_PREFIX)
