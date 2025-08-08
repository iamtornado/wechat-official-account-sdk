#!/usr/bin/env python3

import sys
import os
sys.path.insert(0, 'src')

# Write output to a file since terminal output seems to be not working
with open('test_output.txt', 'w') as f:
    try:
        f.write("Testing WeChat Python SDK...\n")
        
        # Test import
        from wechat_py_sdk import WeChatPublisher
        f.write("✓ Import successful\n")
        
        # Test initialization
        publisher = WeChatPublisher()
        f.write("✓ Publisher created\n")
        
        # Test themes
        themes = publisher.get_themes()
        f.write(f"✓ Found {len(themes)} themes\n")
        
        # Test basic conversion
        sample_md = "# Hello\n\nThis is **bold** text."
        html, metadata = publisher.convert_markdown_string(sample_md)
        f.write(f"✓ Conversion successful, HTML length: {len(html)}\n")
        
        f.write("🎉 All tests passed!\n")
        
    except Exception as e:
        f.write(f"❌ Error: {str(e)}\n")
        import traceback
        f.write(traceback.format_exc())

print("Test completed. Check test_output.txt for results.")