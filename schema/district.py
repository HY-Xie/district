#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
@File    :   district.py
@Time    :   2025/07/31 15:46:07
@Author  :   HY Xie 
@Version :   2.0
@Desc    :   None
@Copyright :   YueCode Intelligence Copyright (c) 2025.
"""


from pydantic import ConfigDict, Field

from backend.common.schema import SchemaBase


class DistrictSchemaBase(SchemaBase):
    """区域基础模型"""

    name: str = Field(..., description="地区名称")
    id: str = Field(..., description="地区编码")
    parent_id: str | None = Field(None, description="父级地区编码")
    # parent_id: int | None = Field(None, description="父级地区 ID")


class CreateDistrictParam(DistrictSchemaBase):
    """创建区域参数"""

    pass


class UpdateDistrictParam(DistrictSchemaBase):
    """更新区域参数"""

    pass


class DeleteDistrictParam(SchemaBase):
    """删除区域参数"""

    pks: list[str] = Field(description="区域编码列表")


class GetDistrictDetail(DistrictSchemaBase):
    """区域详情(不包含子区域)"""

    model_config = ConfigDict(from_attributes=True)

    # id: int = Field(description="区域 ID")
    # parent_id: int | None = Field(None, description="父级地区 ID")
    

class GetDistrictDetailWithChildren(DistrictSchemaBase):
    """区域详情(包含子区域)"""

    children: list[GetDistrictDetail] = Field(
        default_factory=list, description="子区域列表"
    )
