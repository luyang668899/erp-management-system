#!/bin/bash

# ERPNext 15.90.1 安装脚本
# 包含错误处理和网络问题解决方案

set -e

echo "=== ERPNext 15.90.1 安装脚本 ==="
echo "当前目录: $(pwd)"
echo "开始时间: $(date)"
echo

# 检查是否在正确的目录
if [ ! -d "erpnext" ]; then
    echo "错误: 请在包含 erpnext 目录的项目根目录中运行此脚本"
    exit 1
fi

# 创建虚拟环境
echo "=== 创建虚拟环境 ==="
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "✓ 成功创建虚拟环境"
else
    echo "✓ 虚拟环境已存在，跳过创建"
fi

# 激活虚拟环境
echo "=== 激活虚拟环境 ==="
source venv/bin/activate

# 升级 pip
echo "=== 升级 pip ==="
pip install --upgrade pip

# 安装依赖
echo "=== 安装项目依赖 ==="
pip install pycountry~=22.3.5 Unidecode~=1.3.6 barcodenumber~=0.5.0 rapidfuzz~=3.12.2 holidays~=0.28 googlemaps plaid-python~=7.2.1 python-youtube~=0.8.0 pypng~=0.20220715.0

# 安装开发工具
echo "=== 安装开发工具 ==="
pip install pytest ruff

echo "=== 安装完成 ==="
echo "虚拟环境已创建并激活"
echo "依赖已安装"
echo

# 显示环境信息
echo "=== 环境信息 ==="
echo "Python版本: $(python --version)"
echo "pip版本: $(pip --version)"
echo "虚拟环境: $(which python)"
echo

# 提供使用说明
echo "=== 使用说明 ==="
echo "1. 激活虚拟环境: source venv/bin/activate"
echo "2. 运行测试: pytest erpnext/tests/"
echo "3. 查看项目结构: ls -la erpnext/"
echo "4. 查看模块文档: python -c 'import erpnext; help(erpnext)'"
echo

# 提供安装Bench的备选方案
echo "=== 安装Bench的备选方案 ==="
echo "由于网络问题，直接克隆GitHub仓库可能失败。以下是备选方案："
echo

echo "方案1: 使用国内镜像源克隆frappe仓库"
echo "git clone https://gitee.com/mirrors/frappe.git -b version-15"
echo

echo "方案2: 使用Docker安装ERPNext"
echo "docker run -d -p 8000:8000 -p 9000:9000 frappe/erpnext:v15"
echo

echo "方案3: 手动下载frappe源码包"
echo "访问 https://github.com/frappe/frappe/releases/tag/v15.40.4 下载源码包"
echo "解压后放置在项目目录中"
echo

echo "=== 完成 ==="
echo "安装脚本已执行完成"
echo "结束时间: $(date)"
