"""WeChat Official Account API client."""

import requests
import json
import os
from typing import Optional, Dict, Any, Union
from pathlib import Path
import mimetypes
from bs4 import BeautifulSoup
from urllib.parse import urlparse
import tempfile

class WeChatAPIError(Exception):
    """WeChat API error."""
    pass

class WeChatClient:
    """WeChat Official Account API client."""
    
    def __init__(self, app_id: Optional[str] = None, app_secret: Optional[str] = None):
        """
        Initialize WeChat client.
        
        Args:
            app_id: WeChat app ID. If not provided, will try to get from WECHAT_APP_ID env var.
            app_secret: WeChat app secret. If not provided, will try to get from WECHAT_APP_SECRET env var.
        """
        self.app_id = app_id or os.getenv('WECHAT_APP_ID')
        self.app_secret = app_secret or os.getenv('WECHAT_APP_SECRET')
        
        if not self.app_id or not self.app_secret:
            raise ValueError("app_id and app_secret are required. Set them directly or via environment variables WECHAT_APP_ID and WECHAT_APP_SECRET")
        
        self.base_url = "https://api.weixin.qq.com"
        self._access_token: Optional[str] = None
    
    def get_access_token(self) -> str:
        """Get access token from WeChat API."""
        url = f"{self.base_url}/cgi-bin/token"
        params = {
            'grant_type': 'client_credential',
            'appid': self.app_id,
            'secret': self.app_secret
        }
        
        response = requests.get(url, params=params)
        data = response.json()
        
        if 'access_token' in data:
            self._access_token = data['access_token']
            return self._access_token
        elif 'errcode' in data:
            raise WeChatAPIError(f"Failed to get access token. Error code: {data['errcode']}, message: {data.get('errmsg', '')}")
        else:
            raise WeChatAPIError(f"Failed to get access token: {data}")
    
    def upload_media(self, file_path: str, media_type: str = 'image') -> Dict[str, str]:
        """
        Upload media file to WeChat.
        
        Args:
            file_path: Path to the media file
            media_type: Type of media ('image', 'voice', 'video', 'thumb')
            
        Returns:
            Dict containing media_id and url
        """
        if not self._access_token:
            self.get_access_token()
        
        url = f"{self.base_url}/cgi-bin/material/add_material"
        params = {
            'access_token': self._access_token,
            'type': media_type
        }
        
        # Determine content type
        content_type, _ = mimetypes.guess_type(file_path)
        if not content_type:
            content_type = 'application/octet-stream'
        
        with open(file_path, 'rb') as f:
            files = {
                'media': (os.path.basename(file_path), f, content_type)
            }
            
            response = requests.post(url, params=params, files=files)
        
        data = response.json()
        
        if 'errcode' in data:
            raise WeChatAPIError(f"Failed to upload media. Error code: {data['errcode']}, message: {data.get('errmsg', '')}")
        
        # Convert http to https
        if 'url' in data:
            data['url'] = data['url'].replace('http://', 'https://')
        
        return data
    
    def upload_image_from_url(self, image_url: str) -> Dict[str, str]:
        """
        Download and upload image from URL.
        
        Args:
            image_url: URL of the image to upload
            
        Returns:
            Dict containing media_id and url
        """
        # Download image
        response = requests.get(image_url)
        if not response.ok:
            raise WeChatAPIError(f"Failed to download image from URL: {image_url}")
        
        # Get file extension from URL
        parsed_url = urlparse(image_url)
        path = Path(parsed_url.path)
        extension = path.suffix or '.jpg'
        
        # Save to temporary file
        with tempfile.NamedTemporaryFile(suffix=extension, delete=False) as temp_file:
            temp_file.write(response.content)
            temp_path = temp_file.name
        
        try:
            # Upload the temporary file
            return self.upload_media(temp_path, 'image')
        finally:
            # Clean up temporary file
            os.unlink(temp_path)
    
    def process_images_in_html(self, html_content: str) -> tuple[str, Optional[str]]:
        """
        Process images in HTML content - upload them and replace URLs.
        
        Args:
            html_content: HTML content containing images
            
        Returns:
            Tuple of (processed_html, first_image_media_id)
        """
        soup = BeautifulSoup(html_content, 'html.parser')
        images = soup.find_all('img')
        
        first_image_media_id = None
        
        for img in images:
            src = img.get('src')
            if not src:
                continue
            
            try:
                # Skip if already a WeChat image
                if 'mmbiz.qpic.cn' in src:
                    if not first_image_media_id:
                        first_image_media_id = src
                    continue
                
                # Upload image
                if src.startswith('http'):
                    # Remote image
                    result = self.upload_image_from_url(src)
                else:
                    # Local image
                    if not os.path.exists(src):
                        print(f"Warning: Image file not found: {src}")
                        continue
                    result = self.upload_media(src, 'image')
                
                # Replace src with uploaded URL
                img['src'] = result['url']
                
                # Store first image media_id
                if not first_image_media_id:
                    first_image_media_id = result['media_id']
                    
            except Exception as e:
                print(f"Warning: Failed to upload image {src}: {e}")
        
        return str(soup), first_image_media_id
    
    def create_draft(self, title: str, content: str, cover_image: Optional[str] = None) -> Dict[str, Any]:
        """
        Create a draft article in WeChat Official Account.
        
        Args:
            title: Article title
            content: Article HTML content
            cover_image: Cover image path or URL (optional)
            
        Returns:
            Dict containing media_id of the created draft
        """
        if not self._access_token:
            self.get_access_token()
        
        # Process images in content
        processed_content, first_image_media_id = self.process_images_in_html(content)
        
        # Handle cover image
        thumb_media_id = None
        
        if cover_image:
            # Upload cover image
            try:
                if cover_image.startswith('http'):
                    result = self.upload_image_from_url(cover_image)
                else:
                    result = self.upload_media(cover_image, 'image')
                thumb_media_id = result['media_id']
            except Exception as e:
                print(f"Warning: Failed to upload cover image: {e}")
        
        # Use first content image as cover if no cover specified
        if not thumb_media_id:
            if first_image_media_id:
                if first_image_media_id.startswith('https://mmbiz.qpic.cn'):
                    # Need to re-upload WeChat images as cover
                    try:
                        result = self.upload_image_from_url(first_image_media_id)
                        thumb_media_id = result['media_id']
                    except Exception as e:
                        print(f"Warning: Failed to re-upload cover image: {e}")
                else:
                    thumb_media_id = first_image_media_id
        
        if not thumb_media_id:
            raise WeChatAPIError("Cover image is required. Either specify cover_image or include at least one image in the content.")
        
        # Create draft
        url = f"{self.base_url}/cgi-bin/draft/add"
        params = {'access_token': self._access_token}
        
        data = {
            'articles': [{
                'title': title,
                'content': processed_content,
                'thumb_media_id': thumb_media_id,
            }]
        }
        
        # Use ensure_ascii=False to keep Chinese characters unescaped in JSON body
        payload = json.dumps(data, ensure_ascii=False).encode('utf-8')
        headers = {"Content-Type": "application/json; charset=utf-8"}
        response = requests.post(url, params=params, data=payload, headers=headers)
        result = response.json()
        
        if 'errcode' in result:
            raise WeChatAPIError(f"Failed to create draft. Error code: {result['errcode']}, message: {result.get('errmsg', '')}")
        
        return result