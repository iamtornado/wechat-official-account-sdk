"""Main SDK interface for WeChat Official Account publishing."""

from typing import Optional, Dict, Any
from pathlib import Path
from .converter import MarkdownConverter
from .client import WeChatClient
from .themes import get_available_themes, get_theme

class WeChatPublisher:
    """Main interface for converting Markdown and publishing to WeChat Official Account."""
    
    def __init__(self, app_id: Optional[str] = None, app_secret: Optional[str] = None):
        """
        Initialize the WeChat publisher.
        
        Args:
            app_id: WeChat app ID
            app_secret: WeChat app secret
        """
        self.converter = MarkdownConverter()
        self.client = WeChatClient(app_id, app_secret) if app_id and app_secret else None
    
    def convert_markdown_file(self, file_path: str, theme_id: str = "default") -> tuple[str, Dict[str, Any]]:
        """
        Convert a Markdown file to WeChat-compatible HTML.
        
        Args:
            file_path: Path to the Markdown file
            theme_id: Theme to use for styling
            
        Returns:
            Tuple of (html_content, metadata)
        """
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        return self.converter.convert(content, theme_id)
    
    def convert_markdown_string(self, content: str, theme_id: str = "default") -> tuple[str, Dict[str, Any]]:
        """
        Convert Markdown string to WeChat-compatible HTML.
        
        Args:
            content: Markdown content
            theme_id: Theme to use for styling
            
        Returns:
            Tuple of (html_content, metadata)
        """
        return self.converter.convert(content, theme_id)
    
    def publish_markdown_file(self, file_path: str, theme_id: str = "default") -> Dict[str, Any]:
        """
        Convert and publish a Markdown file to WeChat Official Account.
        
        Args:
            file_path: Path to the Markdown file
            theme_id: Theme to use for styling
            
        Returns:
            Dict containing the draft media_id
        """
        if not self.client:
            raise ValueError("WeChat client not initialized. Provide app_id and app_secret.")
        
        # Convert markdown
        html_content, metadata = self.convert_markdown_file(file_path, theme_id)
        
        # Extract title and cover from metadata
        title = metadata.get('title', 'Untitled')
        cover = metadata.get('cover')
        
        # Create draft
        return self.client.create_draft(title, html_content, cover)
    
    def publish_markdown_string(self, content: str, title: Optional[str] = None, 
                              cover: Optional[str] = None, theme_id: str = "default") -> Dict[str, Any]:
        """
        Convert and publish Markdown string to WeChat Official Account.
        
        Args:
            content: Markdown content
            title: Article title (overrides frontmatter)
            cover: Cover image path/URL (overrides frontmatter)
            theme_id: Theme to use for styling
            
        Returns:
            Dict containing the draft media_id
        """
        if not self.client:
            raise ValueError("WeChat client not initialized. Provide app_id and app_secret.")
        
        # Convert markdown
        html_content, metadata = self.convert_markdown_string(content, theme_id)
        
        # Use provided title/cover or fall back to metadata
        final_title = title or metadata.get('title', 'Untitled')
        final_cover = cover or metadata.get('cover')
        
        # Create draft
        return self.client.create_draft(final_title, html_content, final_cover)
    
    def get_themes(self) -> Dict[str, Any]:
        """Get available themes."""
        themes = get_available_themes()
        return {
            theme_id: {
                'id': theme.id,
                'name': theme.name,
                'description': theme.description
            }
            for theme_id, theme in themes.items()
        }
    
    def preview_html(self, content: str, theme_id: str = "default", output_file: Optional[str] = None) -> str:
        """
        Generate HTML preview of the converted content.
        
        Args:
            content: Markdown content
            theme_id: Theme to use
            output_file: Optional file path to save the HTML
            
        Returns:
            HTML content
        """
        html_content, metadata = self.converter.convert(content, theme_id)
        
        # Create a complete HTML document for preview
        title = metadata.get('title', 'Preview')
        full_html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <style>
        body {{
            max-width: 800px;
            margin: 0 auto;
            padding: 20px;
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
        }}
    </style>
</head>
<body>
{html_content}
</body>
</html>"""
        
        if output_file:
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(full_html)
        
        return full_html