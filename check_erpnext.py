#!/usr/bin/env python3

# 简单的ERPNext检查脚本
# 用于了解ERPNext的基本结构和功能

import os
import sys
import importlib.util

# 添加当前目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

print("=== ERPNext 15.90.1 检查脚本 ===")
print(f"当前目录: {os.getcwd()}")
print(f"Python版本: {sys.version}")
print()

# 检查ERPNext包是否可以导入
try:
    import erpnext
    print(f"✓ 成功导入ERPNext包")
    print(f"  版本: {erpnext.__version__}")
    print()
except ImportError as e:
    print(f"✗ 无法导入ERPNext包: {e}")
    print()
    sys.exit(1)

# 检查ERPNext的主要模块
print("=== 检查ERPNext主要模块 ===")

modules_to_check = [
    "erpnext.accounts",
    "erpnext.stock",
    "erpnext.selling",
    "erpnext.buying",
    "erpnext.crm",
    "erpnext.projects",
    "erpnext.hrms",
    "erpnext.assets",
    "erpnext.manufacturing",
    "erpnext.support",
]

for module_name in modules_to_check:
    try:
        module = importlib.import_module(module_name)
        print(f"✓ 成功导入模块: {module_name}")
    except ImportError as e:
        print(f"✗ 无法导入模块: {module_name} - {e}")

print()

# 检查ERPNext的主要功能
print("=== 检查ERPNext主要功能 ===")

try:
    # 检查get_default_company函数
    from erpnext import get_default_company
    print(f"✓ 成功导入get_default_company函数")
    
    # 检查get_default_currency函数
    from erpnext import get_default_currency
    print(f"✓ 成功导入get_default_currency函数")
    
    # 检查is_perpetual_inventory_enabled函数
    from erpnext import is_perpetual_inventory_enabled
    print(f"✓ 成功导入is_perpetual_inventory_enabled函数")
    
    # 检查allow_regional装饰器
    from erpnext import allow_regional
    print(f"✓ 成功导入allow_regional装饰器")
    
    print()
    print("=== ERPNext功能概述 ===")
    print("ERPNext是一个开源的企业资源规划系统，包含以下主要功能模块：")
    print("1. 会计管理 (Accounts)")
    print("2. 库存管理 (Stock)")
    print("3. 销售管理 (Selling)")
    print("4. 采购管理 (Buying)")
    print("5. 客户关系管理 (CRM)")
    print("6. 项目管理 (Projects)")
    print("7. 人力资源管理 (HRMS)")
    print("8. 资产管理 (Assets)")
    print("9. 生产制造 (Manufacturing)")
    print("10. 客户支持 (Support)")
    print()
    print("=== 开发环境设置建议 ===")
    print("1. 使用Docker安装Frappe框架和ERPNext")
    print("   命令: docker-compose -f https://raw.githubusercontent.com/frappe/frappe_docker/main/docker-compose.yml up")
    print()
    print("2. 使用Bench工具安装")
    print("   命令: bench init frappe-bench --frappe-branch version-15")
    print("   然后: bench get-app erpnext --branch version-15")
    print()
    print("3. 本地开发设置")
    print("   - 安装依赖: pip install -r requirements.txt")
    print("   - 运行测试: pytest erpnext/tests/")
    print()
    print("=== 完成 ===")
    
except Exception as e:
    print(f"✗ 检查功能时出错: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
