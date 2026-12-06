# -*- coding: UTF-8 -*-
# @Project : auto_accounting_service
# @File : health.py
# @Author : tangbowen@canway.net
# @Date : 2026/11/10 16:40
"""健康检查接口的响应参数模型。"""

from pydantic import BaseModel, Field


class HealthResponse(BaseModel):
    """健康检查响应"""
    status: str = Field(description="当前后端服务的运行状态")
