"""Example usage of the WeChat Python SDK."""

import os
from src.wechat_py_sdk import WeChatPublisher

def main():
    # Example 1: Convert markdown without publishing
    publisher = WeChatPublisher()
    
    # Create sample markdown content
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

## Math Support

The SDK supports mathematical formulas:

$$E = mc^2$$

And inline math like $x^2 + y^2 = z^2$.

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

![Sample Image](https://via.placeholder.com/600x300)

That's it! Happy publishing! 🚀
"""
    
    print("Available themes:")
    themes = publisher.get_themes()
    for theme_id, theme_info in themes.items():
        print(f"  {theme_id}: {theme_info['name']} - {theme_info['description']}")
    
    print("\nConverting markdown with 'rainbow' theme...")
    html_content, metadata = publisher.convert_markdown_string(sample_markdown, "rainbow")
    
    print(f"Title: {metadata.get('title', 'N/A')}")
    print(f"Description: {metadata.get('description', 'N/A')}")
    print(f"Cover: {metadata.get('cover', 'N/A')}")
    
    # Save preview HTML
    preview_html = publisher.preview_html(sample_markdown, "rainbow", "preview.html")
    print("Preview saved to preview.html")
    
    # Example 2: Publishing (requires credentials)
    app_id = os.getenv('WECHAT_APP_ID')
    app_secret = os.getenv('WECHAT_APP_SECRET')
    
    if app_id and app_secret:
        print("\nWeChat credentials found, testing publishing...")
        
        # Initialize with credentials
        publisher_with_creds = WeChatPublisher(app_id, app_secret)
        
        try:
            # This would actually publish to WeChat
            # result = publisher_with_creds.publish_markdown_string(sample_markdown, theme_id="rainbow")
            # print(f"Successfully published! Media ID: {result['media_id']}")
            print("Publishing disabled in example (uncomment to test)")
        except Exception as e:
            print(f"Publishing failed: {e}")
    else:
        print("\nNo WeChat credentials found in environment variables.")
        print("Set WECHAT_APP_ID and WECHAT_APP_SECRET to test publishing.")
    
    print("\nExample completed!")

if __name__ == "__main__":
    main()