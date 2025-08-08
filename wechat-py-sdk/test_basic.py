#!/usr/bin/env python3
"""Basic test script for the WeChat SDK."""

import sys
import os
sys.path.insert(0, 'src')

def main():
    try:
        print("Testing WeChat Python SDK...")
        
        # Test import
        from wechat_py_sdk import WeChatPublisher
        print("✓ Import successful")
        
        # Test initialization
        publisher = WeChatPublisher()
        print("✓ Publisher created")
        
        # Test themes
        themes = publisher.get_themes()
        print(f"✓ Found {len(themes)} themes:")
        for theme_id, theme_info in list(themes.items())[:3]:  # Show first 3
            print(f"  - {theme_id}: {theme_info['name']}")
        
        # Test conversion
        sample_md = """---
title: Test Article
description: A test article
---

# Hello World

This is a **test** article with *italic* text.

```python
print("Hello, WeChat!")
```

- Item 1
- Item 2
- Item 3
"""
        
        print("\n✓ Testing markdown conversion...")
        html_content, metadata = publisher.convert_markdown_string(sample_md, "default")
        print(f"✓ Converted successfully. Title: {metadata.get('title')}")
        print(f"✓ HTML length: {len(html_content)} characters")
        
        # Test preview generation
        preview_html = publisher.preview_html(sample_md, "rainbow", "test_preview.html")
        print("✓ Preview HTML generated and saved to test_preview.html")
        
        print("\n🎉 All tests passed!")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())