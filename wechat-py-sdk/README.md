# WeChat Python SDK

A powerful Python SDK for converting Markdown files to WeChat Official Account compatible format and publishing them as drafts. This project is a Python reimplementation of the excellent [wenyan-mcp](https://github.com/caol64/wenyan-mcp) project.

## Features

- 🎨 **Multiple Beautiful Themes**: 8 built-in themes for different styles
- 📝 **Markdown to HTML Conversion**: Full markdown support with extensions
- 🖼️ **Automatic Image Upload**: Handles both local and remote images
- 📱 **WeChat API Integration**: Direct publishing to WeChat Official Account drafts
- 🎯 **CSS Processing**: Advanced CSS variable replacement and inline styling
- 🔧 **Easy to Use**: Simple API for both conversion and publishing
- ⚡ **Fast and Reliable**: Built with modern Python practices

## Installation

This project uses [uv](https://github.com/astral-sh/uv) for dependency management:

```bash
git clone <repository-url>
cd wechat-py-sdk
uv sync
```

## Quick Start

### Basic Conversion

```python
from wechat_py_sdk import WeChatPublisher

# Initialize publisher (no credentials needed for conversion only)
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
print(f"Converted article: {metadata['title']}")
```

### Publishing to WeChat

```python
from wechat_py_sdk import WeChatPublisher

# Initialize with WeChat credentials
publisher = WeChatPublisher(
    app_id="your_wechat_app_id",
    app_secret="your_wechat_app_secret"
)

# Publish markdown file
result = publisher.publish_markdown_file("article.md", theme_id="lapis")
print(f"Draft created with media_id: {result['media_id']}")

# Or publish markdown string
result = publisher.publish_markdown_string(
    markdown_content,
    title="My Article",
    theme_id="default"
)
```

### Environment Variables

You can also set credentials via environment variables:

```bash
export WECHAT_APP_ID="your_app_id"
export WECHAT_APP_SECRET="your_app_secret"
```

Then initialize without parameters:
```python
publisher = WeChatPublisher()  # Will use env vars
```

## Available Themes

| Theme ID | Name | Description |
|----------|------|-------------|
| `default` | Default | A clean, classic layout ideal for long-form reading |
| `orangeheart` | OrangeHeart | A vibrant and elegant theme in warm orange tones |
| `rainbow` | Rainbow | A colorful, lively theme with a clean layout |
| `lapis` | Lapis | A minimal and refreshing theme in cool blue tones |
| `pie` | Pie | Inspired by sspai.com and Misty — modern, sharp, and stylish |
| `maize` | Maize | A crisp, light theme with a soft maize palette |
| `purple` | Purple | Clean and minimalist, with a subtle purple accent |
| `phycat` | phycat | 物理猫-薄荷：a mint-green theme with clear structure and hierarchy |

## Markdown Frontmatter

Add metadata to your markdown files using frontmatter:

```markdown
---
title: Your Article Title
description: Brief description (will appear as a quote at the top)
cover: /path/to/cover-image.jpg  # or https://example.com/image.jpg
---

# Your Article Content

Your markdown content here...
```

- **title**: Required for publishing (used as article title)
- **description**: Optional (appears as a quote at the beginning)
- **cover**: Optional cover image (local path or URL). If not provided, the first image in the content will be used

## Supported Markdown Features

- **Headers** (H1-H6) with theme-specific styling
- **Text formatting**: bold, italic, strikethrough
- **Code blocks** with syntax highlighting
- **Inline code** with proper styling
- **Lists**: ordered and unordered
- **Tables** with responsive design
- **Links** with hover effects
- **Images** with automatic upload and optimization
- **Blockquotes** with theme styling
- **Math formulas** (inline and block, using LaTeX syntax)
- **Footnotes** and references

## API Reference

### WeChatPublisher

Main class for converting and publishing content.

#### Methods

- `convert_markdown_file(file_path, theme_id="default")` → `(html, metadata)`
- `convert_markdown_string(content, theme_id="default")` → `(html, metadata)`
- `publish_markdown_file(file_path, theme_id="default")` → `{media_id: ...}`
- `publish_markdown_string(content, title=None, cover=None, theme_id="default")` → `{media_id: ...}`
- `get_themes()` → `{theme_id: {name, description, ...}, ...}`
- `preview_html(content, theme_id="default", output_file=None)` → `html`

### WeChatClient

Low-level WeChat API client.

#### Methods

- `get_access_token()` → `str`
- `upload_media(file_path, media_type="image")` → `{media_id, url}`
- `upload_image_from_url(image_url)` → `{media_id, url}`
- `create_draft(title, content, cover_image=None)` → `{media_id: ...}`

## Image Handling

The SDK automatically handles images in your markdown:

1. **Local images**: Automatically uploaded to WeChat's media service
2. **Remote images**: Downloaded and re-uploaded to WeChat
3. **Cover images**: Can be specified in frontmatter or auto-selected from content
4. **WeChat images**: Existing WeChat images (mmbiz.qpic.cn) are preserved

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
```

## WeChat Official Account Setup

1. **Get API Credentials**: 
   - Log into WeChat Official Account Platform
   - Go to Development → Basic Configuration
   - Get your App ID and App Secret

2. **IP Whitelist**: 
   - Add your server IP to the IP whitelist
   - This is required for API calls to work

3. **Permissions**: 
   - Ensure your account has permission to create drafts
   - Some features may require account verification

## Examples

See `example.py` for comprehensive usage examples including:
- Converting markdown with different themes
- Publishing to WeChat Official Account
- Handling images and metadata
- Error handling

## Development

This project uses modern Python development practices:

- **uv** for dependency management
- **Type hints** throughout the codebase
- **Comprehensive error handling**
- **Modular architecture** for easy extension

### Project Structure

```
src/wechat_py_sdk/
├── __init__.py          # Main exports
├── sdk.py              # High-level SDK interface
├── client.py           # WeChat API client
├── converter.py        # Markdown to HTML converter
├── themes.py           # Theme management
├── themes/             # CSS theme files
├── highlight_styles/   # Code highlighting styles
└── mac_style.css      # Additional code block styling
```

## Contributing

Contributions are welcome! Please feel free to submit issues and pull requests.

## Credits

This project is inspired by and based on the excellent [wenyan-mcp](https://github.com/caol64/wenyan-mcp) project by caol64. The original project provides an MCP server for WeChat Official Account publishing with beautiful themes.

## License

Apache License Version 2.0
