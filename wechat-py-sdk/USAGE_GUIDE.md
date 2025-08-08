# WeChat Python SDK - Usage Guide

## Quick Start

### 1. Installation

```bash
cd wechat-py-sdk
uv sync  # Install dependencies
```

### 2. Basic Usage

#### Convert Markdown to HTML (No WeChat credentials needed)

```python
from wechat_py_sdk import WeChatPublisher

# Initialize publisher
publisher = WeChatPublisher()

# Convert markdown string
markdown_content = """---
title: My Article
description: A great article about Python
---

# Hello World

This is **bold** and this is *italic*.

```python
print("Hello, WeChat!")
```
"""

html_content, metadata = publisher.convert_markdown_string(markdown_content, theme_id="rainbow")
print(f"Title: {metadata['title']}")
print(f"HTML length: {len(html_content)} characters")
```

#### Convert Markdown File

```python
# Convert a markdown file
html_content, metadata = publisher.convert_markdown_file("article.md", theme_id="lapis")
```

#### Generate Preview HTML

```python
# Generate a complete HTML preview
preview_html = publisher.preview_html(markdown_content, "default", "preview.html")
# This creates a complete HTML document that you can open in a browser
```

### 3. Publishing to WeChat (Requires Credentials)

#### Setup Credentials

Option 1: Environment Variables
```bash
export WECHAT_APP_ID="your_app_id"
export WECHAT_APP_SECRET="your_app_secret"
```

Option 2: Direct Parameters
```python
publisher = WeChatPublisher(
    app_id="your_app_id", 
    app_secret="your_app_secret"
)
```

#### Publish Markdown

```python
# Publish markdown file
result = publisher.publish_markdown_file("article.md", theme_id="rainbow")
print(f"Draft created with media_id: {result['media_id']}")

# Publish markdown string
result = publisher.publish_markdown_string(
    markdown_content,
    title="Override Title",  # Optional: override frontmatter title
    cover="path/to/cover.jpg",  # Optional: override frontmatter cover
    theme_id="default"
)
print(f"Draft created with media_id: {result['media_id']}")
```

## Available Themes

```python
# List all available themes
themes = publisher.get_themes()
for theme_id, theme_info in themes.items():
    print(f"{theme_id}: {theme_info['name']} - {theme_info['description']}")
```

**Available Themes:**
- `default`: Clean, classic layout
- `orangeheart`: Vibrant orange tones
- `rainbow`: Colorful and lively
- `lapis`: Cool blue tones
- `pie`: Modern and sharp (inspired by sspai.com)
- `maize`: Soft maize palette
- `purple`: Minimalist with purple accent
- `phycat`: Mint-green with clear hierarchy

## Markdown Features

### Frontmatter
```markdown
---
title: Article Title (required for publishing)
description: Brief description (appears as quote at top)
cover: /path/to/image.jpg or https://example.com/image.jpg
---
```

### Supported Elements
- **Headers**: H1-H6 with theme-specific styling
- **Text**: Bold, italic, strikethrough
- **Code**: Inline code and code blocks with syntax highlighting
- **Lists**: Ordered and unordered lists
- **Tables**: Responsive tables
- **Links**: With hover effects
- **Images**: Automatic upload and optimization
- **Blockquotes**: Theme-styled quotes
- **Math**: LaTeX formulas (inline: `$x^2$`, block: `$$E=mc^2$$`)

### Images
- **Local images**: Automatically uploaded to WeChat
- **Remote images**: Downloaded and re-uploaded
- **Cover images**: Auto-selected from content if not specified
- **Formats**: JPG, PNG, GIF supported

## Error Handling

```python
from wechat_py_sdk import WeChatPublisher, WeChatAPIError

try:
    publisher = WeChatPublisher(app_id="invalid", app_secret="invalid")
    result = publisher.publish_markdown_string("# Test")
except WeChatAPIError as e:
    print(f"WeChat API error: {e}")
except ValueError as e:
    print(f"Configuration error: {e}")
except Exception as e:
    print(f"Unexpected error: {e}")
```

## Low-Level API

If you need more control, you can use the individual components:

```python
from wechat_py_sdk import MarkdownConverter, WeChatClient

# Just convert markdown
converter = MarkdownConverter()
html, metadata = converter.convert(markdown_content, "rainbow")

# Just use WeChat API
client = WeChatClient(app_id="...", app_secret="...")
access_token = client.get_access_token()
media_result = client.upload_media("image.jpg")
draft_result = client.create_draft("Title", html_content, "cover.jpg")
```

## Tips

1. **Image Optimization**: Use high-quality images as they'll be compressed by WeChat
2. **Theme Selection**: Preview different themes to see which works best for your content
3. **Content Structure**: Use clear headings and proper markdown structure
4. **Testing**: Always test with the preview HTML before publishing
5. **IP Whitelist**: Make sure your server IP is in WeChat's whitelist

## Examples

See `example.py` and `run_example.py` for complete working examples.

Run the example:
```bash
uv run python run_example.py
```

This will generate `example_results.txt` with the output and `preview.html` for browser preview.