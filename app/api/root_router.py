"""根路由集合，注册不携带业务版本前缀的基础接口。"""

from fastapi import APIRouter

from app.api.routes.service_info import router as service_info_router

# 保存根路由集合，服务信息等基础接口固定挂在根路径。
root_router = APIRouter()

root_router.include_router(service_info_router)
