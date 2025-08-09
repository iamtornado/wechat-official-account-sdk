# WeChat Markdown SDK

一个强大的 Python SDK，用于将 Markdown 文件转换为微信公众号兼容格式并发布为草稿。本项目是优秀的 [wenyan-mcp](https://github.com/caol64/wenyan-mcp) 项目的 Python 重实现。

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/License-Apache%202.0-green.svg)](LICENSE)
[![WeChat](https://img.shields.io/badge/WeChat-微信公众号-orange.svg)](https://mp.weixin.qq.com/)

[English](README.md) | [中文](README_zh.md)

## ✨ 功能特性

- 🎨 **8 个精美主题**: Default, Rainbow, Lapis, OrangeHeart, Pie, Maize, Purple, PhyCat
- 📝 **完整 Markdown 支持**: 标题、代码块、表格、列表、图片、数学公式
- 🖼️ **智能图片处理**: 自动上传本地和远程图片
- 📱 **微信 API 集成**: 直接发布到微信公众号草稿箱
- 🎯 **高级 CSS 处理**: 变量替换、内联样式、伪元素
- 🔧 **易用 API**: 简单的转换和发布方法
- ⚡ **现代 Python**: 类型提示、错误处理、模块化架构
- 🌏 **UTF-8 支持**: 完整的中文字符支持
- 🖥️ **macOS 风格代码块**: 精美的代码块装饰

## 🚀 快速开始

### 安装

本项目使用 [uv](https://github.com/astral-sh/uv) 进行依赖管理：

```bash
# 克隆仓库
git clone https://github.com/your-username/wechat-markdown-sdk.git
cd wechat-markdown-sdk

# 安装依赖
uv sync

# 测试安装
PYTHONPATH=src uv run python -c "from wechat_py_sdk import WeChatPublisher; print('✅ 安装成功！')"
```

### 基本使用

#### 1. 转换 Markdown 为 HTML（无需微信凭证）

```python
from wechat_py_sdk import WeChatPublisher

# 初始化发布器
publisher = WeChatPublisher()

# 转换 markdown 字符串
markdown_content = """
---
title: 我的第一篇文章
description: 一篇关于 Python 和微信的精彩文章
---

# 你好微信！👋

这是一个**强大**的 Python SDK，可以将 Markdown 转换为微信兼容的 HTML。

## 功能特性

- 🎨 精美主题
- 📝 完整 markdown 支持
- 🖼️ 自动图片上传
- 📱 直接发布

```python
print("Hello, WeChat!")


> This is a blockquote with important information.



# 使用 rainbow 主题转换
html_content, metadata = publisher.convert_markdown_string(markdown_content, theme_id="rainbow")
print(f"✅ 转换完成: {metadata['title']}")
print(f"📊 HTML 长度: {len(html_content)} 字符")
```

#### 2. 转换 Markdown 文件

```python
# 转换 markdown 文件
html_content, metadata = publisher.convert_markdown_file("article.md", theme_id="lapis")
print(f"标题: {metadata.get('title', '无标题')}")
```

#### 3. 生成预览 HTML

```python
# 生成完整的 HTML 文档用于浏览器预览
preview_html = publisher.preview_html(markdown_content, "default", "preview.html")
print("📁 预览已保存到 preview.html")
```

### 发布到微信公众号

#### 设置微信凭证

**选项 1: 环境变量**
```bash
export WECHAT_APP_ID="your_app_id"
export WECHAT_APP_SECRET="your_app_secret"
```

**选项 2: 直接参数**
```python
publisher = WeChatPublisher(
    app_id="your_app_id",
    app_secret="your_app_secret"
)
```

#### 发布文章

```python
# 发布 markdown 文件
result = publisher.publish_markdown_file("article.md", theme_id="lapis")
print(f"🎉 草稿创建成功，media_id: {result['media_id']}")

# 发布 markdown 字符串
result = publisher.publish_markdown_string(
    markdown_content,
    title="覆盖标题",  # 可选：覆盖 frontmatter
    cover="path/to/cover.jpg",  # 可选：覆盖 frontmatter
    theme_id="default"
)
print(f"🎉 草稿创建成功，media_id: {result['media_id']}")
```

## 🎨 可用主题

| 主题 ID | 名称 | 预览 | 描述 |
|----------|------|---------|-------------|
| `default` | Default | 🎯 | 干净、经典的布局，适合长文阅读 |
| `rainbow` | Rainbow | 🌈 | 色彩丰富、活泼的主题，布局清晰 |
| `lapis` | Lapis | 💎 | 极简清新的主题，采用冷蓝色调 |
| `orangeheart` | OrangeHeart | 🧡 | 充满活力的优雅主题，采用暖橙色调 |
| `pie` | Pie | 🥧 | 受 sspai.com 启发 - 现代、锐利、时尚 |
| `maize` | Maize | 🌽 | 清爽的浅色主题，采用柔和的玉米色调 |
| `purple` | Purple | 💜 | 简洁极简，带有微妙的紫色点缀 |
| `phycat` | phycat | 🐱 | 物理猫-薄荷：薄荷绿主题，层次清晰 |

### 主题使用示例

```python
# 列出所有可用主题
themes = publisher.get_themes()
for theme_id, theme_info in themes.items():
    print(f"{theme_id}: {theme_info['name']} - {theme_info['description']}")

# 尝试不同主题
for theme_id in ['default', 'rainbow', 'lapis', 'purple']:
    html, meta = publisher.convert_markdown_string("# 测试", theme_id)
    print(f"{theme_id}: {len(html)} 字符")
```

## 📝 Markdown 功能

### Frontmatter 支持

在 markdown 文件中添加元数据：

```markdown
---
title: 你的文章标题（发布时必需）
description: 简短描述（在顶部显示为引用）
cover: /path/to/cover.jpg  # 或 https://example.com/image.jpg
---

# 你的文章内容

你的 markdown 内容在这里...
```

### 支持的元素

- **标题** (H1-H6) 带有主题特定样式
- **文本格式**: **粗体**、*斜体*、~~删除线~~
- **代码块** 带有语法高亮和 macOS 风格装饰
- **行内代码** 带有适当样式
- **列表**: 有序和无序
- **表格** 带有响应式设计
- **链接** 带有悬停效果
- **图片** 带有自动上传和优化
- **引用块** 带有主题样式
- **数学公式**: 行内 `$x^2$` 和块级 `$$E=mc^2$$`
- **脚注** 和引用

### 代码块示例

````markdown
# Python 代码
```python
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

print(fibonacci(10))
```

# JavaScript 代码
```javascript
function greet(name) {
    return `Hello, ${name}!`;
}

console.log(greet("World"));
```

# Bash 命令
```bash
#!/bin/bash
echo "Hello from bash!"
ls -la
pwd
```
````

## 🖼️ 图片处理

SDK 自动处理 markdown 中的图片：

### 支持的图片类型

1. **本地图片**: `![Alt](/path/to/image.jpg)`
2. **远程图片**: `![Alt](https://example.com/image.jpg)`
3. **封面图片**: 在 frontmatter 中指定或从内容中自动选择
4. **微信图片**: 现有的微信图片 (mmbiz.qpic.cn) 会被保留

### 图片处理

```python
# 本地图片会自动上传
markdown = """
![本地图片](/path/to/local/image.jpg)
![远程图片](https://example.com/remote.jpg)
"""

# 图片在转换/发布过程中会被处理
html, metadata = publisher.convert_markdown_string(markdown)
```

## 🔧 API 参考

### WeChatPublisher

用于转换和发布内容的主类。

#### 方法

| 方法 | 描述 | 返回值 |
|--------|-------------|---------|
| `convert_markdown_file(file_path, theme_id="default")` | 转换 markdown 文件为 HTML | `(html, metadata)` |
| `convert_markdown_string(content, theme_id="default")` | 转换 markdown 字符串为 HTML | `(html, metadata)` |
| `publish_markdown_file(file_path, theme_id="default")` | 转换并发布文件 | `{media_id: ...}` |
| `publish_markdown_string(content, title=None, cover=None, theme_id="default")` | 转换并发布字符串 | `{media_id: ...}` |
| `get_themes()` | 获取可用主题 | `{theme_id: {name, description, ...}, ...}` |
| `preview_html(content, theme_id="default", output_file=None)` | 生成预览 HTML | `html` |

### WeChatClient

低级微信 API 客户端。

#### 方法

| 方法 | 描述 | 返回值 |
|--------|-------------|---------|
| `get_access_token()` | 获取微信访问令牌 | `str` |
| `upload_media(file_path, media_type="image")` | 上传媒体文件 | `{media_id, url}` |
| `upload_image_from_url(image_url)` | 下载并上传图片 | `{media_id, url}` |
| `create_draft(title, content, cover_image=None)` | 创建草稿文章 | `{media_id: ...}` |

## 🛠️ 错误处理

```python
from wechat_py_sdk import WeChatPublisher, WeChatAPIError

try:
    # 使用凭证初始化
    publisher = WeChatPublisher(app_id="your_id", app_secret="your_secret")
    
    # 发布文章
    result = publisher.publish_markdown_string("# 测试文章")
    print(f"✅ 成功: {result['media_id']}")
    
except WeChatAPIError as e:
    print(f"❌ 微信 API 错误: {e}")
    # 常见错误: 45003 (标题过长), 40001 (无效凭证)
    
except ValueError as e:
    print(f"❌ 配置错误: {e}")
    # 缺少 app_id/app_secret
    
except FileNotFoundError as e:
    print(f"❌ 文件未找到: {e}")
    # Markdown 文件不存在
    
except Exception as e:
    print(f"❌ 意外错误: {e}")
```

## 📱 微信公众号设置

### 1. 获取 API 凭证

1. 登录 [微信公众号平台](https://mp.weixin.qq.com/)
2. 进入 **开发** → **基本配置**
3. 复制你的 **App ID** 和 **App Secret**

### 2. 配置 IP 白名单

1. 在同一个基本配置页面
2. 将你的服务器 IP 添加到 **IP 白名单**
3. 这是 API 调用工作的必要条件

### 3. 验证权限

- 确保你的账户有创建草稿的权限
- 某些功能可能需要账户验证
- 检查你的账户是否处于受限状态

## 📚 示例

### 完整工作示例

```python
from wechat_py_sdk import WeChatPublisher

def main():
    # 初始化发布器
    publisher = WeChatPublisher()
    
    # 示例 markdown 内容
    markdown = """---
title: Python SDK for WeChat
description: 一个强大的微信发布工具
cover: https://example.com/cover.jpg
---

# 欢迎使用微信 SDK

这个 SDK 让发布文章到微信变得简单。

## 功能特性

- 🎨 精美主题
- 📝 完整 markdown 支持
- 🖼️ 自动图片上传

```python
from wechat_py_sdk import WeChatPublisher
publisher = WeChatPublisher()
result = publisher.publish_markdown_string(content)
```
"""
    
    # 使用不同主题转换
    themes = ['default', 'rainbow', 'lapis']
    for theme in themes:
        html, meta = publisher.convert_markdown_string(markdown, theme)
        print(f"{theme}: {len(html)} 字符")
    
    # 生成预览
    preview_html = publisher.preview_html(markdown, "default", "preview.html")
    print("✅ 预览已生成！")

if __name__ == "__main__":
    main()
```

### 带错误处理的发布

```python
from wechat_py_sdk import WeChatPublisher, WeChatAPIError

def publish_article(markdown_file, app_id, app_secret):
    try:
        publisher = WeChatPublisher(app_id, app_secret)
        result = publisher.publish_markdown_file(markdown_file, "rainbow")
        print(f"✅ 发布成功！Media ID: {result['media_id']}")
        return result
    except WeChatAPIError as e:
        print(f"❌ 微信 API 错误: {e}")
        return None
    except Exception as e:
        print(f"❌ 错误: {e}")
        return None

# 使用
result = publish_article("article.md", "your_app_id", "your_app_secret")
```

## 🏗️ 开发

### 项目结构

```
wechat-markdown-sdk/
├── src/wechat_py_sdk/          # 主 SDK 包
│   ├── __init__.py             # 主导出
│   ├── sdk.py                  # 高级 SDK 接口
│   ├── client.py               # 微信 API 客户端
│   ├── converter.py            # Markdown 到 HTML 转换器
│   ├── themes.py               # 主题管理
│   ├── themes/                 # CSS 主题文件
│   ├── highlight_styles/       # 代码高亮样式
│   └── mac_style.css          # macOS 风格代码块
├── example_markdown_files/     # 示例 markdown 文件
├── README.md                   # 英文文档
├── README_zh.md               # 中文文档
├── USAGE_GUIDE.md             # 详细使用指南
├── pyproject.toml             # 项目配置
├── example.py                 # 基本示例
├── run_example.py             # 综合示例
└── .gitignore                 # Git 忽略规则
```

### 开发设置

```bash
# 克隆仓库
git clone https://github.com/your-username/wechat-markdown-sdk.git
cd wechat-markdown-sdk

# 安装依赖
uv sync

# 运行测试
PYTHONPATH=src uv run python quick_test.py
PYTHONPATH=src uv run python run_example.py

# 检查测试输出
cat test_output.txt
cat example_results.txt
```

### 关键技术

- **Python 3.11+**: 带有类型提示的现代 Python
- **uv**: 快速的 Python 包管理器
- **BeautifulSoup4**: HTML 解析和操作
- **Markdown**: 带有扩展的 Markdown 处理
- **Requests**: 微信 API 的 HTTP 客户端
- **CSSUtils**: CSS 处理和操作
- **Pygments**: 语法高亮

## 🤝 贡献

我们欢迎贡献！以下是你可以帮助的方式：

### 报告问题

1. 首先检查现有问题
2. 创建新问题时包含：
   - 问题的清晰描述
   - 重现步骤
   - 预期与实际行为
   - 环境详情

### 提交 Pull Request

1. Fork 仓库
2. 创建功能分支: `git checkout -b feature/amazing-feature`
3. 进行更改
4. 如果适用，添加测试
5. 提交: `git commit -m '添加精彩功能'`
6. 推送: `git push origin feature/amazing-feature`
7. 打开 Pull Request

### 开发指南

- 遵循 PEP 8 样式指南
- 为新函数添加类型提示
- 为新方法包含文档字符串
- 彻底测试你的更改
- 如果需要，更新文档

## 📄 许可证

本项目采用 Apache License Version 2.0 许可证 - 详情请参阅 [LICENSE](LICENSE) 文件。

## 🙏 致谢

本项目受优秀的 [wenyan-mcp](https://github.com/caol64/wenyan-mcp) 项目启发并基于该项目。原项目提供了用于微信公众号发布的 MCP 服务器，具有精美的主题。

## 📞 支持

- 📧 **问题**: [GitHub Issues](https://github.com/your-username/wechat-markdown-sdk/issues)
- 📖 **文档**: [USAGE_GUIDE.md](USAGE_GUIDE.md)
- 🐛 **Bug**: 请提供详细的重现步骤
- 💡 **功能请求**: 我们欢迎新想法！

---

**为微信开发者社区用心制作 ❤️**
