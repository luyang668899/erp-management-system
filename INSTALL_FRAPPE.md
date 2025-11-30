# 安装Frappe框架以运行ERPNext 15.90.1

## 问题分析

运行`pytest erpnext/tests/`时出现以下错误：
```
ModuleNotFoundError: No module named 'frappe'
```

这是因为ERPNext 15.90.1依赖于Frappe框架（版本>=15.40.4,<16.0.0），但我们还没有安装它。

## 解决方案

### 方案1：手动下载Frappe源码包（推荐，解决网络问题）

1. **下载Frappe 15.40.4源码包**
   - 访问GitHub发布页面：https://github.com/frappe/frappe/releases/tag/v15.40.4
   - 下载`Source code (zip)`或`Source code (tar.gz)`
   - 将下载的文件解压到`/Users/luyang/kaifa/`目录
   - 重命名解压后的目录为`frappe`

2. **将Frappe添加到Python路径**
   ```bash
   # 在虚拟环境中激活后运行
   export PYTHONPATH="/Users/luyang/kaifa/frappe:$PYTHONPATH"
   ```

3. **验证安装**
   ```bash
   python -c "import frappe; print(f'Frappe版本: {frappe.__version__}')"
   ```

### 方案2：使用国内镜像源克隆Frappe仓库

```bash
# 使用Gitee镜像源克隆Frappe仓库
git clone https://gitee.com/mirrors/frappe.git -b version-15 /Users/luyang/kaifa/frappe

# 将Frappe添加到Python路径
export PYTHONPATH="/Users/luyang/kaifa/frappe:$PYTHONPATH"
```

### 方案3：使用Docker运行完整的ERPNext环境

```bash
# 拉取ERPNext 15镜像
docker pull frappe/erpnext:v15

# 运行ERPNext容器
docker run -d -p 8000:8000 -p 9000:9000 frappe/erpnext:v15

# 访问ERPNext
# http://localhost:8000
# 默认用户名: Administrator
# 默认密码: admin
```

## 配置ERPNext使用Frappe框架

### 方法1：临时设置PYTHONPATH

```bash
# 激活虚拟环境
source venv/bin/activate

# 设置PYTHONPATH
export PYTHONPATH="/Users/luyang/kaifa/frappe:$PYTHONPATH"

# 验证Frappe是否可以导入
python -c "import frappe; print(f'Frappe版本: {frappe.__version__}')"

# 运行ERPNext测试
pytest erpnext/tests/
```

### 方法2：永久添加到虚拟环境

```bash
# 激活虚拟环境
source venv/bin/activate

# 创建sitecustomize.py文件
cat > venv/lib/python3.13/site-packages/sitecustomize.py << EOF
import sys
sys.path.insert(0, '/Users/luyang/kaifa/frappe')
EOF

# 验证设置
python -c "import sys; print('/Users/luyang/kaifa/frappe' in sys.path)"
```

## 验证安装

```bash
# 激活虚拟环境
source venv/bin/activate

# 验证Frappe导入
python -c "import frappe; print(f'Frappe版本: {frappe.__version__}')"

# 验证ERPNext导入
python -c "import erpnext; print(f'ERPNext版本: {erpnext.__version__}')"

# 运行单个测试文件
pytest erpnext/tests/test_init.py -v
```

## 常见问题及解决方案

### 问题1：下载Frappe源码包速度慢
**解决方案**：使用国内镜像站下载，如：
- https://ghproxy.com/https://github.com/frappe/frappe/archive/refs/tags/v15.40.4.zip
- https://mirror.ghproxy.com/https://github.com/frappe/frappe/archive/refs/tags/v15.40.4.zip

### 问题2：Frappe版本不匹配
**解决方案**：确保下载的Frappe版本是15.40.4或更高版本，但低于16.0.0

### 问题3：运行测试时出现其他依赖错误
**解决方案**：安装缺少的依赖
```bash
pip install -r /Users/luyang/kaifa/frappe/requirements.txt
```

## 下一步

1. 选择上述方案之一安装Frappe框架
2. 配置ERPNext使用Frappe框架
3. 验证安装
4. 运行ERPNext测试
5. 开始开发或使用ERPNext

## 参考链接

- Frappe框架GitHub仓库：https://github.com/frappe/frappe
- ERPNext GitHub仓库：https://github.com/frappe/erpnext
- Frappe文档：https://frappeframework.com/docs/
- ERPNext文档：https://docs.erpnext.com/