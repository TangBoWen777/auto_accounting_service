"""服务基本信息接口的响应参数模型。"""

from pydantic import BaseModel, Field


class ServiceInfoResponse(BaseModel):
    """服务基本信息响应

    Attributes:
        name: 当前后端服务的名称。
        version: 当前后端服务的版本号。
        status: 当前后端服务的运行状态。
    """

    # 保存当前后端服务的名称。
    name: str = Field(description="当前后端服务的名称")

    # 保存当前后端服务的版本号。
    version: str = Field(description="当前后端服务的版本号")

    # 保存当前后端服务的运行状态。
    status: str = Field(description="当前后端服务的运行状态")
