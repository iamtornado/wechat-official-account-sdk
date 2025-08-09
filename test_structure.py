#!/usr/bin/env python3
import sys
sys.path.insert(0, 'src')

try:
    from wechat_py_sdk import WeChatPublisher
    publisher = WeChatPublisher()
    themes = publisher.get_themes()
    print("✅ SDK works with simplified structure!")
    print(f"📊 Found {len(themes)} themes")
    print("🎯 Ready for GitHub upload!")
except Exception as e:
    print(f"❌ Error: {e}")
