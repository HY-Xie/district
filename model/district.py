#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
@File    :   district.py
@Time    :   2025/07/31 20:36:29
@Author  :   HY Xie
@Version :   2.0
@Desc    :   None
@Copyright :   YueCode Intelligence Copyright (c) 2025.
"""

from __future__ import annotations

from typing import Optional

from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.common.model import DataClassBase


class District(DataClassBase):
    """区域表"""

    __tablename__ = 'sys_district'

    id: Mapped[str] = mapped_column(
        String(20), primary_key=True, unique=True, index=True, sort_order=-999, comment='地区编码(主键)'
    )
    name: Mapped[str] = mapped_column(String(100), unique=False, comment='名称')  # e.g. 北京市 北京市

    # 父级地区一对多
    parent_id: Mapped[str | None] = mapped_column(
        ForeignKey('sys_district.id', ondelete='RESTRICT'),
        default=None,
        comment='父级地区编码',
    )

    parent: Mapped[Optional['District']] = relationship(
        init=False,
        back_populates='children',
        remote_side=[id],
        foreign_keys=[parent_id],
    )
    children: Mapped[Optional[list['District']]] = relationship(
        init=False, back_populates='parent', foreign_keys=[parent_id]
    )


# 添加调试打印
if __name__ == '__main__':
    print(f'DistrictArea类定义: {District}')
    print(f'DistrictArea是否为类: {isinstance(District, type)}')
    try:
        from inspect import isclass

        print(f'inspect.isclass(District): {isclass(District)}')
    except ImportError:
        print('无法导入inspect模块')
