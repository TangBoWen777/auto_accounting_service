# -*- coding: UTF-8 -*-
# @Project : auto_accounting_service
# @File : constants.py
# @Author : tangbowen@canway.net
# @Date : 2026/11/10

"""应用级常量定义，集中管理服务元信息与接口路径，避免业务代码中出现魔法值。"""

# 保存应用展示名称，用于接口文档标题和服务信息响应。
APP_TITLE = "自动记账服务"

# 保存应用功能描述，用于接口文档说明。
APP_DESCRIPTION = "基于支付截图识别的个人自动记账后端服务"

# 保存当前服务版本号，发布新版本时统一在此修改。
APP_VERSION = "0.1.0"

# 保存业务接口统一的版本前缀，接口升级时新增，接口升级时新增前缀而不是破坏旧接口
API_V1_PREFIX = "/api/v1"

# 保存服务信息接口的路径，该接口固定挂在根路径不参与版本前缀。
ROOT_PATH = "/"

# 保存健康检查接口在业务路由中的相对路径。
HEALTH_PATH = "/health"

# 保存服务信息接口返回的运行状态文本。
SERVICE_STATUS_RUNNING = "running"

# 保存健康检查接口返回的健康状态文本。
SERVICE_STATUS_OK = "ok"
