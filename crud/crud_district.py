#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
@File    :   crud_district.py
@Time    :   2025/07/31 16:41:27
@Author  :   HY Xie 
@Version :   2.0
@Desc    :   None
@Copyright :   YueCode Intelligence Copyright (c) 2025.
"""

from typing import Sequence

from fastapi import Request
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy_crud_plus import CRUDPlus

from backend.common.security.permission import filter_data_permission
from backend.plugin.district.model.district import District
from backend.plugin.district.schema.district import (
    CreateDistrictParam,
    UpdateDistrictParam,
)


class CRUDDistrict(CRUDPlus[District]):
    """地区 CRUD 类"""

    async def get_district_by_pk(
        self, db: AsyncSession, district_id: int
    ) -> District | None:
        """
        获取地区详情

        :param db: 数据库会话对象
        :param district_id: 地区 ID
        :return:
        """
        return await self.select_model_by_column(db, id=district_id)

    async def get_district_by_parent(
        self,
        db: AsyncSession,
        parent_id: str = None,
        parent_id_list: list[str] = None,
    ) -> Sequence[District]:
        """
        根据父ID获取地区

        :param db: 数据库会话对象
        :param parent_id: 父地区编码
        :param parent_id_list: 父地区编码列表
        :return:
        """

        if parent_id_list is None:
            parent_id_list = []

        filters = dict()
        if parent_id:
            filters.update(parent_id=parent_id)
        if parent_id_list:
            filters.update(parent_id__in=parent_id_list)
        if not filters:
            filters.update(parent_id=None)
        return await self.select_models_order(
            db, sort_columns="id", sort_orders="asc", **filters
        )

    async def delete(self, db: AsyncSession, district_ids: list[str]) -> int:
        """
        批量删除地区

        :param db: 数据库会话对象
        :param district_ids: 地区编码列表
        :return:
        """
        return await self.delete_model_by_column(
            db, allow_multiple=True, id__in=district_ids
        )

    async def get_all(
        self, request: Request, db: AsyncSession, name: str | None, id: str | None
    ) -> Sequence[District]:
        """
        获取所有地区

        :param request: FastAPI 请求对象
        :param db:  数据库会话对象
        :param name: 地区名称
        :param id: 地区编码
        :return:
        """
        # filters = {"del_flag": 0}
        filters = dict()

        if name is not None:
            filters["name__like"] = f"%{name}%"
        if id is not None:
            filters["id__like"] = f"%{id}%"
        data_filtered = await filter_data_permission(db, request)
        return await self.select_models_order(
            db, "id", "asc", data_filtered, **filters
        )
        # return await self.select_models(db, data_filtered, **filters)

    async def create(
        self, db: AsyncSession, obj: CreateDistrictParam
    ) -> None:
        """
        创建地区

        :param db: 数据库会话对象
        :param obj: 创建地区参数
        :return:
        """
        await self.create_model(db, obj)

    async def update(
        self, db: AsyncSession, id: str, obj: UpdateDistrictParam
    ) -> int:
        """
        更新地区

        :param db: 数据库会话对象
        :param id: 地区 编码
        :param obj: 更新地区参数
        :return:
        """
        return await self.update_model(db, id, obj)


district_dao: CRUDDistrict = CRUDDistrict(District)
