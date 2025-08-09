# WeChat Markdown SDK

A powerful Python SDK for converting Markdown files to WeChat Official Account compatible format and publishing them as drafts. This project is a Python reimplementation of the excellent [wenyan-mcp](https://github.com/caol64/wenyan-mcp) project.

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/License-Apache%202.0-green.svg)](LICENSE)
[![WeChat](https://img.shields.io/badge/WeChat-Official%20Account-orange.svg)](https://mp.weixin.qq.com/)

[English](README.md) | [中文](README_zh.md)

## ✨ Features

- 🎨 **8 Beautiful Themes**: Default, Rainbow, Lapis, OrangeHeart, Pie, Maize, Purple, PhyCat
- 📝 **Full Markdown Support**: Headers, code blocks, tables, lists, images, math formulas
- 🖼️ **Smart Image Handling**: Automatic upload for local and remote images
- 📱 **WeChat API Integration**: Direct publishing to WeChat Official Account drafts
- 🎯 **Advanced CSS Processing**: Variable replacement, inline styling, pseudo-elements
- 🔧 **Easy-to-Use API**: Simple methods for conversion and publishing
- ⚡ **Modern Python**: Type hints, error handling, modular architecture
- 🌏 **UTF-8 Support**: Full Chinese character support
- 🖥️ **macOS-Style Code Blocks**: Beautiful code block decorations

## 🚀 Quick Start

### Installation

This project uses [uv](https://github.com/astral-sh/uv) for dependency management:

```bash
# Clone the repository
git clone https://github.com/your-username/wechat-markdown-sdk.git
cd wechat-markdown-sdk

# Install dependencies
uv sync

# Test installation
PYTHONPATH=src uv run python -c "from wechat_py_sdk import WeChatPublisher; print('✅ Installation successful!')"
```

### Basic Usage

#### 1. Convert Markdown to HTML (No WeChat credentials needed)

```python
from wechat_py_sdk import WeChatPublisher

# Initialize publisher
publisher = WeChatPublisher()

# Convert markdown string
markdown_content = """---
title: My First Article
description: A great article about Python and WeChat
---

# Hello WeChat! 👋

This is a **powerful** Python SDK that converts Markdown to WeChat-compatible HTML.

## Features

- 🎨 Beautiful themes
- 📝 Full markdown support
- 🖼️ Automatic image upload
- 📱 Direct publishing

```python
print("Hello, WeChat!")

> This is a blockquote with important information.
"""

# Convert with rainbow theme
html_content, metadata = publisher.convert_markdown_string(markdown_content, theme_id="rainbow")
print(f"✅ Converted: {metadata['title']}")
print(f"📊 HTML length: {len(html_content)} characters")
```

#### 2. Convert Markdown File

```python
# Convert a markdown file
html_content, metadata = publisher.convert_markdown_file("article.md", theme_id="lapis")
print(f"Title: {metadata.get('title', 'Untitled')}")
```

#### 3. Generate Preview HTML

```python
# Generate a complete HTML document for browser preview
preview_html = publisher.preview_html(markdown_content, "default", "preview.html")
print("📁 Preview saved to preview.html")
```

### Publishing to WeChat Official Account

#### Setup WeChat Credentials

**Option 1: Environment Variables**
```bash
export WECHAT_APP_ID="your_app_id"
export WECHAT_APP_SECRET="your_app_secret"
```

**Option 2: Direct Parameters**
```python
publisher = WeChatPublisher(
    app_id="your_app_id",
    app_secret="your_app_secret"
)
```

#### Publish Articles

```python
# Publish markdown file
result = publisher.publish_markdown_file("article.md", theme_id="lapis")
print(f"🎉 Draft created with media_id: {result['media_id']}")

# Publish markdown string
result = publisher.publish_markdown_string(
    markdown_content,
    title="Override Title",  # Optional: override frontmatter
    cover="path/to/cover.jpg",  # Optional: override frontmatter
    theme_id="default"
)
print(f"🎉 Draft created with media_id: {result['media_id']}")
```

## 🎨 Available Themes

| Theme ID | Name | Preview | Description |
|----------|------|---------|-------------|
| `default` | Default | 🎯 | Clean, classic layout ideal for long-form reading |
| `rainbow` | Rainbow | 🌈 | Colorful, lively theme with clean layout |
| `lapis` | Lapis | 💎 | Minimal and refreshing theme in cool blue tones |
| `orangeheart` | OrangeHeart | 🧡 | Vibrant and elegant theme in warm orange tones |
| `pie` | Pie | 🥧 | Inspired by sspai.com - modern, sharp, and stylish |
| `maize` | Maize | 🌽 | Crisp, light theme with soft maize palette |
| `purple` | Purple | 💜 | Clean and minimalist with subtle purple accent |
| `phycat` | phycat | 🐱 | 物理猫-薄荷：mint-green theme with clear hierarchy |

### Theme Usage Examples

```python
# List all available themes
themes = publisher.get_themes()
for theme_id, theme_info in themes.items():
    print(f"{theme_id}: {theme_info['name']} - {theme_info['description']}")

# Try different themes
for theme_id in ['default', 'rainbow', 'lapis', 'purple']:
    html, meta = publisher.convert_markdown_string("# Test", theme_id)
    print(f"{theme_id}: {len(html)} characters")
```

## 📝 Markdown Features

### Frontmatter Support

Add metadata to your markdown files:

```markdown
---
title: Your Article Title (required for publishing)
description: Brief description (appears as quote at top)
cover: /path/to/cover.jpg  # or https://example.com/image.jpg
---

# Your Article Content

Your markdown content here...
```

### Supported Elements

- **Headers** (H1-H6) with theme-specific styling
- **Text formatting**: **bold**, *italic*, ~~strikethrough~~
- **Code blocks** with syntax highlighting and macOS-style decorations
- **Inline code** with proper styling
- **Lists**: ordered and unordered
- **Tables** with responsive design
- **Links** with hover effects
- **Images** with automatic upload and optimization
- **Blockquotes** with theme styling
- **Math formulas**: inline `$x^2$` and block `$$E=mc^2$$`
- **Footnotes** and references

### Code Block Examples

````markdown
# Python Code
```python
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

print(fibonacci(10))
```

# JavaScript Code
```javascript
function greet(name) {
    return `Hello, ${name}!`;
}

console.log(greet("World"));
```

# Bash Commands
```bash
#!/bin/bash
echo "Hello from bash!"
ls -la
pwd
```
````

## 🖼️ Image Handling

The SDK automatically handles images in your markdown:

### Supported Image Types

1. **Local images**: `![Alt](/path/to/image.jpg)`
2. **Remote images**: `![Alt](https://example.com/image.jpg)`
3. **Cover images**: Specified in frontmatter or auto-selected from content
4. **WeChat images**: Existing WeChat images (mmbiz.qpic.cn) are preserved

### Image Processing

```python
# Local images are automatically uploaded
markdown = """
![Local Image](/path/to/local/image.jpg)
![Remote Image](https://example.com/remote.jpg)
"""

# Images are processed during conversion/publishing
html, metadata = publisher.convert_markdown_string(markdown)
```

## 🔧 API Reference

### WeChatPublisher

Main class for converting and publishing content.

#### Methods

| Method | Description | Returns |
|--------|-------------|---------|
| `convert_markdown_file(file_path, theme_id="default")` | Convert markdown file to HTML | `(html, metadata)` |
| `convert_markdown_string(content, theme_id="default")` | Convert markdown string to HTML | `(html, metadata)` |
| `publish_markdown_file(file_path, theme_id="default")` | Convert and publish file | `{media_id: ...}` |
| `publish_markdown_string(content, title=None, cover=None, theme_id="default")` | Convert and publish string | `{media_id: ...}` |
| `get_themes()` | Get available themes | `{theme_id: {name, description, ...}, ...}` |
| `preview_html(content, theme_id="default", output_file=None)` | Generate preview HTML | `html` |

### WeChatClient

Low-level WeChat API client.

#### Methods

| Method | Description | Returns |
|--------|-------------|---------|
| `get_access_token()` | Get WeChat access token | `str` |
| `upload_media(file_path, media_type="image")` | Upload media file | `{media_id, url}` |
| `upload_image_from_url(image_url)` | Download and upload image | `{media_id, url}` |
| `create_draft(title, content, cover_image=None)` | Create draft article | `{media_id: ...}` |

## 🛠️ Error Handling

```python
from wechat_py_sdk import WeChatPublisher, WeChatAPIError

try:
    # Initialize with credentials
    publisher = WeChatPublisher(app_id="your_id", app_secret="your_secret")
    
    # Publish article
    result = publisher.publish_markdown_string("# Test Article")
    print(f"✅ Success: {result['media_id']}")
    
except WeChatAPIError as e:
    print(f"❌ WeChat API error: {e}")
    # Common errors: 45003 (title too long), 40001 (invalid credentials)
    
except ValueError as e:
    print(f"❌ Configuration error: {e}")
    # Missing app_id/app_secret
    
except FileNotFoundError as e:
    print(f"❌ File not found: {e}")
    # Markdown file doesn't exist
    
except Exception as e:
    print(f"❌ Unexpected error: {e}")
```

## 📱 WeChat Official Account Setup

### 1. Get API Credentials

1. Log into [WeChat Official Account Platform](https://mp.weixin.qq.com/)
2. Go to **Development** → **Basic Configuration**
3. Copy your **App ID** and **App Secret**

### 2. Configure IP Whitelist

1. In the same Basic Configuration page
2. Add your server IP to the **IP Whitelist**
3. This is required for API calls to work

### 3. Verify Permissions

- Ensure your account has permission to create drafts
- Some features may require account verification
- Check that your account is not in a restricted state

## 📚 Examples

### Complete Working Example

```python
from wechat_py_sdk import WeChatPublisher

def main():
    # Initialize publisher
    publisher = WeChatPublisher()
    
    # Sample markdown content
    markdown = """---
title: Python SDK for WeChat
description: A powerful tool for WeChat publishing
cover: https://example.com/cover.jpg
---

# Welcome to WeChat SDK

This SDK makes it easy to publish articles to WeChat.

## Features

- 🎨 Beautiful themes
- 📝 Full markdown support
- 🖼️ Automatic image upload

```python
from wechat_py_sdk import WeChatPublisher
publisher = WeChatPublisher()
result = publisher.publish_markdown_string(content)
```
"""
    
    # Convert with different themes
    themes = ['default', 'rainbow', 'lapis']
    for theme in themes:
        html, meta = publisher.convert_markdown_string(markdown, theme)
        print(f"{theme}: {len(html)} characters")
    
    # Generate preview
    preview_html = publisher.preview_html(markdown, "default", "preview.html")
    print("✅ Preview generated!")

if __name__ == "__main__":
    main()
```

### Publishing with Error Handling

```python
from wechat_py_sdk import WeChatPublisher, WeChatAPIError

def publish_article(markdown_file, app_id, app_secret):
    try:
        publisher = WeChatPublisher(app_id, app_secret)
        result = publisher.publish_markdown_file(markdown_file, "rainbow")
        print(f"✅ Published! Media ID: {result['media_id']}")
        return result
    except WeChatAPIError as e:
        print(f"❌ WeChat API error: {e}")
        return None
    except Exception as e:
        print(f"❌ Error: {e}")
        return None

# Usage
result = publish_article("article.md", "your_app_id", "your_app_secret")
```

## 🏗️ Development

### Project Structure

```
wechat-markdown-sdk/
├── src/wechat_py_sdk/          # Main SDK package
│   ├── __init__.py             # Main exports
│   ├── sdk.py                  # High-level SDK interface
│   ├── client.py               # WeChat API client
│   ├── converter.py            # Markdown to HTML converter
│   ├── themes.py               # Theme management
│   ├── themes/                 # CSS theme files
│   ├── highlight_styles/       # Code highlighting styles
│   └── mac_style.css          # macOS-style code blocks
├── example_markdown_files/     # Example markdown files
├── README.md                   # English documentation
├── README_zh.md               # Chinese documentation
├── USAGE_GUIDE.md             # Detailed usage guide
├── pyproject.toml             # Project configuration
├── example.py                 # Basic examples
├── run_example.py             # Comprehensive examples
└── .gitignore                 # Git ignore rules
```

### Development Setup

```bash
# Clone repository
git clone https://github.com/your-username/wechat-markdown-sdk.git
cd wechat-markdown-sdk

# Install dependencies
uv sync

# Run tests
PYTHONPATH=src uv run python quick_test.py
PYTHONPATH=src uv run python run_example.py

# Check test outputs
cat test_output.txt
cat example_results.txt
```

### Key Technologies

- **Python 3.11+**: Modern Python with type hints
- **uv**: Fast Python package manager
- **BeautifulSoup4**: HTML parsing and manipulation
- **Markdown**: Markdown processing with extensions
- **Requests**: HTTP client for WeChat API
- **CSSUtils**: CSS processing and manipulation
- **Pygments**: Syntax highlighting

## 🤝 Contributing

We welcome contributions! Here's how you can help:

### Reporting Issues

1. Check existing issues first
2. Create a new issue with:
   - Clear description of the problem
   - Steps to reproduce
   - Expected vs actual behavior
   - Environment details

### Submitting Pull Requests

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Make your changes
4. Add tests if applicable
5. Commit: `git commit -m 'Add amazing feature'`
6. Push: `git push origin feature/amazing-feature`
7. Open a Pull Request

### Development Guidelines

- Follow PEP 8 style guidelines
- Add type hints to new functions
- Include docstrings for new methods
- Test your changes thoroughly
- Update documentation if needed

## 📄 License

This project is licensed under the Apache License Version 2.0 - see the [LICENSE](LICENSE) file for details.

## 🙏 Credits

This project is inspired by and based on the excellent [wenyan-mcp](https://github.com/caol64/wenyan-mcp) project by caol64. The original project provides an MCP server for WeChat Official Account publishing with beautiful themes.

## 📞 Support

- 📧 **Issues**: [GitHub Issues](https://github.com/your-username/wechat-markdown-sdk/issues)
- 📖 **Documentation**: [USAGE_GUIDE.md](USAGE_GUIDE.md)
- 🐛 **Bugs**: Please report with detailed steps to reproduce
- 💡 **Feature Requests**: We welcome new ideas!

---

**Made with ❤️ for the WeChat developer community**
