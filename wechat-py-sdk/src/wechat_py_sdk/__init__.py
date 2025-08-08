"""
WeChat Official Account Python SDK

A Python SDK for converting Markdown files to WeChat Official Account compatible format
and publishing them as drafts. Based on the wenyan-mcp project.
"""

from .client import WeChatClient, WeChatAPIError
from .themes import Theme, get_available_themes
from .converter import MarkdownConverter
from .sdk import WeChatPublisher

__version__ = "0.1.0"
__all__ = ["WeChatClient", "WeChatAPIError", "Theme", "get_available_themes", "MarkdownConverter", "WeChatPublisher"]