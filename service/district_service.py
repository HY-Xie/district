#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
@File    :   district_service.py
@Time    :   2025/07/31 16:39:28
@Author  :   HY Xie 
@Version :   2.0
@Desc    :   None
@Copyright :   YueCode Intelligence Copyright (c) 2025.
"""

from typing import Any

from fastapi import Request

from backend.common.exception import errors
from backend.database.db import async_db_session
from backend.plugin.district.crud.crud_district import district_dao
from backend.plugin.district.model.district import District
from backend.plugin.district.schema.district import (
    CreateDistrictParam,
    DeleteDistrictParam,
    UpdateDistrictParam,
)
from backend.utils.build_tree import get_tree_data
from backend.utils.serializers import select_list_serialize


class DistrictService:
    """地区服务类"""

    @staticmethod
    async def get_district_by_pk(*, pk: str) -> District:
        """
        获取地区详情

        :param pk: 地区编码
        :return:
        """
        async with async_db_session() as db:
            district = await district_dao.get_district_by_pk(db, pk)
            if not district:
                raise errors.NotFoundError(msg="地区不存在")
            return district

    @staticmethod
    async def get_tree(
        *, request: Request, name: str | None = None, pk: str | None = None
    ) -> list[dict[str, Any]]:
        """
        获取地区树

        :param request:
        :param name:
        :param pk:
        :return:
        """
        async with async_db_session() as db:
            district_select = await district_dao.get_all(request, db, name, pk)
            # districts_tree = get_tree_data(district_select, key=lambda x: x["sort"])
            districts_tree = get_tree_data(district_select, is_sort=True, sort_key="id")
            return districts_tree

    @staticmethod
    async def get_all_districts(
        *, request: Request, name: str | None = None, pk: str | None = None
    ) -> list[dict[str, Any]]:
        """
        获取所有地区(非树)

        :param name:
        :param pk:
        :return:
        """
        async with async_db_session() as db:
            districts = await district_dao.get_all(request, db, name, pk)
            serialized_districts = select_list_serialize(districts)
            return serialized_districts

    @staticmethod
    async def get_district_by_parent(
        *, parent_pk: str
    ) -> list[dict[str, Any]]:
        async with async_db_session() as db:
            queried_districts = await district_dao.get_district_by_parent(
                db, parent_id=parent_pk
            )
            serialized_district_list = select_list_serialize(queried_districts)
            if serialized_district_list:
                id_list = [item.id for item in queried_districts]
                district_list = await district_dao.get_district_by_parent(
                    db, parent_id_list=id_list
                )
                # for item in serialized_district_list:
                #     has_children = False
                #     for district in district_list:
                #         if item["id"] == district.parent_id:
                #             has_children = True
                #             break
                #     item["hasChildren"] = has_children

                # 提取所有 parent_id 到集合中，用于快速查找
                parent_ids = {district.parent_id for district in district_list}
                # 使用列表推导式代替循环，检查每个 item 是否有子区域
                for item in serialized_district_list:
                    item["hasChildren"] = item["id"] in parent_ids
            return serialized_district_list

    @staticmethod
    async def delete(*, obj: DeleteDistrictParam) -> int:
        """
        删除地区

        :param obj: 删除地区参数
        :return:
        """
        async with async_db_session.begin() as db:
            count = await district_dao.delete(db, obj.pks)
            return count

    @staticmethod
    async def create(*, obj: CreateDistrictParam) -> None:
        """
        创建地区

        :param obj: 创建地区参数
        :return:
        """
        async with async_db_session.begin() as db:
            district = await district_dao.get_district_by_pk(db, obj.id)
            if district:
                raise errors.ConflictError(msg="地区编码已存在")

            if obj.parent_id:
                parent = await district_dao.get_district_by_pk(db, obj.parent_id)
                if not parent:
                    raise errors.NotFoundError(msg="父地区不存在")

            await district_dao.create(db, obj)

    @staticmethod
    async def update(*, pk: str, obj: UpdateDistrictParam) -> None:
        """
        更新地区


        :param pk: 地区编码
        :param obj: 更新地区参数
        :return:
        """
        async with async_db_session.begin() as db:
            district = await district_dao.get_district_by_pk(db, pk)
            if not district:
                raise errors.NotFoundError(msg="地区不存在")

            if obj.parent_id:
                parent = await district_dao.get_district_by_pk(db, obj.parent_id)
                if not parent:
                    raise errors.NotFoundError(msg="父地区不存在")
                if parent.id == obj.id:
                    raise errors.ConflictError(msg="父地区不能是自己")

            if obj.id:
                district = await district_dao.get_district_by_pk(db, obj.id)
                if district and district.id != pk:
                    raise errors.ConflictError(msg="地区编码已存在")
            count = await district_dao.update(db, pk, obj)
            return count


district_service: DistrictService = DistrictService()
