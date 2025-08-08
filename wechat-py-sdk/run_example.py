#!/usr/bin/env python3

import sys
import os
sys.path.insert(0, 'src')

from wechat_py_sdk import WeChatPublisher

def main():
    with open('example_results.txt', 'w', encoding='utf-8') as f:
        try:
            f.write("Running WeChat Python SDK Example\n")
            f.write("=" * 40 + "\n\n")
            
            # Initialize publisher
            publisher = WeChatPublisher()
            
            # Show available themes
            f.write("Available themes:\n")
            themes = publisher.get_themes()
            for theme_id, theme_info in themes.items():
                f.write(f"  {theme_id}: {theme_info['name']} - {theme_info['description']}\n")
            
            # Sample markdown content
            sample_markdown = """---
title: Python SDK for WeChat Official Account
description: A powerful Python SDK for converting Markdown to WeChat-compatible format
cover: https://example.com/cover.jpg
---

# Welcome to WeChat Python SDK

This is a **powerful** Python SDK that helps you convert Markdown files to WeChat Official Account compatible format.

## Features

- 🎨 Multiple beautiful themes
- 📝 Markdown to HTML conversion
- 🖼️ Automatic image upload
- 📱 WeChat API integration

## Code Example

```python
from wechat_py_sdk import WeChatPublisher

# Initialize publisher
publisher = WeChatPublisher(app_id="your_app_id", app_secret="your_app_secret")

# Convert and publish
result = publisher.publish_markdown_string(markdown_content)
print(f"Draft created with media_id: {result['media_id']}")
```

## Lists and Tables

### Features List
1. Easy to use
2. Highly customizable
3. Production ready

| Theme | Description |
|-------|-------------|
| Default | Clean and classic |
| Rainbow | Colorful and vibrant |
| Lapis | Cool blue tones |

> This is a blockquote with important information.

That's it! Happy publishing! 🚀
"""
            
            f.write(f"\nConverting markdown with 'rainbow' theme...\n")
            html_content, metadata = publisher.convert_markdown_string(sample_markdown, "rainbow")
            
            f.write(f"Title: {metadata.get('title', 'N/A')}\n")
            f.write(f"Description: {metadata.get('description', 'N/A')}\n")
            f.write(f"Cover: {metadata.get('cover', 'N/A')}\n")
            f.write(f"HTML length: {len(html_content)} characters\n")
            
            # Generate preview
            preview_html = publisher.preview_html(sample_markdown, "rainbow", "preview.html")
            f.write("Preview HTML generated and saved to preview.html\n")
            
            # Test different themes
            f.write("\nTesting different themes:\n")
            for theme_id in ['default', 'lapis', 'purple']:
                html, meta = publisher.convert_markdown_string("# Test\n\nThis is a **test**.", theme_id)
                f.write(f"  {theme_id}: HTML length {len(html)} characters\n")
            
            f.write(f"\n🎉 Example completed successfully!\n")
            
        except Exception as e:
            f.write(f"❌ Error: {str(e)}\n")
            import traceback
            f.write(traceback.format_exc())

if __name__ == "__main__":
    main()
    print("Example completed. Check example_results.txt for details.")