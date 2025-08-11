#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
@File    :   district.py
@Time    :   2025/07/31 21:46:22
@Author  :   HY Xie 
@Version :   2.0
@Desc    :   None
@Copyright :   YueCode Intelligence Copyright (c) 2025.
"""


from typing import Annotated, Any

from fastapi import APIRouter, Depends, Path, Query, Request

from backend.common.response.response_schema import ResponseSchemaModel, response_base
from backend.common.security.jwt import DependsJwtAuth
from backend.common.security.permission import RequestPermission
from backend.common.security.rbac import DependsRBAC
from backend.plugin.district.schema.district import (
    CreateDistrictParam,
    DeleteDistrictParam,
    GetDistrictDetail,
    UpdateDistrictParam,
)
from backend.plugin.district.service.district_service import district_service

router = APIRouter()


@router.get("/tree", summary="获取地区树", dependencies=[DependsJwtAuth])
async def get_district_tree(
    request: Request,
    name: Annotated[str | None, Query(description="地区名称")] = None,
    pk: Annotated[str | None, Query(description="地区编码")] = None,
) -> ResponseSchemaModel[list[dict[str, Any]]]:
    districts = await district_service.get_tree(request=request, name=name, pk=pk)
    return response_base.success(data=districts)


@router.get("/list", summary="获取所有地区(非树)", dependencies=[DependsJwtAuth])
async def get_all_districts(
    request: Request,
    name: Annotated[str | None, Query(description="地区名称")] = None,
    pk: Annotated[str | None, Query(description="地区编码")] = None,
) -> ResponseSchemaModel[list[dict[str, Any]]]:
    districts = await district_service.get_all_districts(
        request=request, name=name, pk=pk
    )
    return response_base.success(data=districts)


@router.get("/parent", summary="根据父级获取地区数据", dependencies=[DependsJwtAuth])
async def get_district_by_parent(
    parent_pk: Annotated[str | None, Query(description="父级地区编码")] = None,
) -> ResponseSchemaModel[list[dict[str, Any]]]:
    districts = await district_service.get_district_by_parent(parent_pk=parent_pk)
    return response_base.success(data=districts)


@router.get("/{pk}", summary="获取地区详情", dependencies=[DependsJwtAuth])
async def get_district_by_pk(
    pk: Annotated[str, Path(description="地区编码")]
) -> ResponseSchemaModel[GetDistrictDetail]:
    data = await district_service.get_district_by_pk(pk=pk)
    return response_base.success(data=data)


@router.delete(
    "/",
    summary="删除地区(支持批量删除)",
    dependencies=[Depends(RequestPermission("sys:district:del")), DependsRBAC],
)
async def delete_districts(obj: DeleteDistrictParam) -> ResponseSchemaModel:
    count = await district_service.delete(obj=obj)
    return response_base.success() if count > 0 else response_base.fail()


@router.post(
    "/",
    summary="创建地区",
    dependencies=[Depends(RequestPermission("sys:district:add")), DependsRBAC],
)
async def create_district(obj: CreateDistrictParam) -> ResponseSchemaModel:
    await district_service.create(obj=obj)
    return response_base.success()


@router.put(
    "/{pk}",
    summary="更新地区",
    dependencies=[Depends(RequestPermission("sys:district:edit")), DependsRBAC],
)
async def update_district(
    pk: Annotated[str, Path(description="地区 编码")],
    obj: UpdateDistrictParam,
) -> ResponseSchemaModel:
    count = await district_service.update(pk=pk, obj=obj)
    return response_base.success() if count > 0 else response_base.fail()
