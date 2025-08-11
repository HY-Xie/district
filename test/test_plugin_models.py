#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import importlib
import inspect

from functools import lru_cache


# 模拟import_module_cached函数
@lru_cache(maxsize=512)
def import_module_cached(module_path: str):
    return importlib.import_module(module_path)


# 测试district_area模块
print("测试district_area模块:")
module_path = "backend.plugin.district_area.model"
print(f"导入模块: {module_path}")

try:
    module = import_module_cached(module_path)
    print(f"成功导入模块: {module}")

    # 获取模块中的所有类
    print("\n模块中的成员:")
    for name, obj in inspect.getmembers(module):
        print(f"名称: {name}, 类型: {type(obj)}")
        print(f"是否为类: {inspect.isclass(obj)}")
        print("------------------------------")

except Exception as e:
    print(f"导入模块失败: {e}")

# 直接导入District类
print("\n尝试直接导入District类:")

try:
    from backend.plugin.district.model.district import District

    print(f"成功导入类: {District}")
    print(f"是否为类: {isinstance(District, type)}")
    print(f"inspect.isclass: {inspect.isclass(District)}")

except Exception as e:
    print(f"导入类失败: {e}")
