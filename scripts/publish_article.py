#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
WeChat Article Publisher with AI Cover Generation
Publishes formatted articles to WeChat Official Account draft box with AI-generated cover images
"""

import os
import sys
import json
import argparse
import requests
from pathlib import Path
from urllib.parse import urlparse, unquote
from pathlib import PurePosixPath

class WeChatDraftPublisher:
    def __init__(self):
        """Initialize with WeChat API credentials"""
        self.app_id = os.getenv('WECHAT_APP_ID')
        self.app_secret = os.getenv('WECHAT_APP_SECRET')
        self.dashscope_api_key = os.getenv('DASHSCOPE_API_KEY')
        self.access_token = None
        
        if not self.app_id or not self.app_secret:
            raise ValueError("WECHAT_APP_ID and WECHAT_APP_SECRET must be set")
        if not self.dashscope_api_key:
            raise ValueError("DASHSCOPE_API_KEY must be set")

    def get_access_token(self):
        """Get WeChat API access token"""
        url = f"https://api.weixin.qq.com/cgi-bin/token?grant_type=client_credential&appid={self.app_id}&secret={self.app_secret}"
        response = requests.get(url)
        data = response.json()
        
        if 'access_token' not in data:
            raise Exception(f"Failed to get access token: {data}")
            
        self.access_token = data['access_token']
        return self.access_token

    def generate_ai_cover_image(self, prompt, model="z-image-turbo", size="1024*1024"):
        """Generate AI cover image using DashScope API"""
        print(f"🎨 Generating AI cover image with {model}...")
        print(f"📝 Prompt: {prompt}")
        
        # Create image generation task
        create_url = "https://dashscope.aliyuncs.com/api/v1/services/aigc/text2image/image-synthesis"
        headers = {
            'Authorization': f'Bearer {self.dashscope_api_key}',
            'X-DashScope-Async': 'enable',
            'Content-Type': 'application/json'
        }
        payload = {
            "model": model,
            "input": {"prompt": prompt},
            "parameters": {"size": size, "n": 1}
        }
        
        response = requests.post(create_url, headers=headers, json=payload)
        task_data = response.json()
        
        if 'output' not in task_data or 'task_id' not in task_data['output']:
            raise Exception(f"Failed to create image task: {task_data}")
        
        task_id = task_data['output']['task_id']
        print(f"✅ Task created successfully, task_id: {task_id}")
        
        # Wait for task completion
        import time
        max_attempts = 30
        for attempt in range(max_attempts):
            print(f"⏳ Waiting for image generation to complete... (attempt {attempt + 1})")
            time.sleep(5)
            
            # Check task status
            status_url = f"https://dashscope.aliyuncs.com/api/v1/tasks/{task_id}"
            status_response = requests.get(status_url, headers={'Authorization': f'Bearer {self.dashscope_api_key}'})
            status_data = status_response.json()
            
            if status_data.get('output', {}).get('task_status') == 'SUCCEEDED':
                image_url = status_data['output']['results'][0]['url']
                print(f"✅ Image generated successfully!")
                print(f"🖼️ Image URL: {image_url}")
                return image_url
            elif status_data.get('output', {}).get('task_status') == 'FAILED':
                raise Exception(f"Image generation failed: {status_data}")
        
        raise Exception(f"Image generation timeout after {max_attempts} attempts")

    def download_image(self, image_url, output_path):
        """Download image from URL"""
        print(f"📥 Downloading image from: {image_url}")
        response = requests.get(image_url)
        if response.status_code != 200:
            raise Exception(f"Failed to download image: {response.status_code}")
        
        with open(output_path, 'wb') as f:
            f.write(response.content)
        print(f"✅ Image downloaded to {output_path}")
        return output_path

    def upload_permanent_media(self, image_path, access_token):
        """Upload image as permanent media (required for draft cover)"""
        print("📤 Uploading cover image as PERMANENT media...")
        upload_url = f"https://api.weixin.qq.com/cgi-bin/material/add_material?access_token={access_token}&type=image"
        
        with open(image_path, 'rb') as f:
            files = {'media': f}
            upload_response = requests.post(upload_url, files=files)
        
        upload_data = upload_response.json()
        if 'media_id' not in upload_data:
            raise Exception(f"Failed to upload permanent media: {upload_data}")
        
        print(f"✅ Permanent media uploaded successfully, media_id: {upload_data['media_id']}")
        return upload_data['media_id']

    def format_markdown_to_html(self, markdown_content):
        """Convert Markdown to WeChat-optimized HTML"""
        # Basic Markdown to HTML conversion
        html_content = markdown_content
        
        # Handle headers
        lines = html_content.split('\n')
        formatted_lines = []
        for line in lines:
            if line.startswith('# '):
                formatted_lines.append(f'<h1 style="font-size:24px; color:#2c3e50; line-height:1.2; letter-spacing:1px; text-align:center; margin:0.5em 0;">{line[2:]}</h1>')
            elif line.startswith('## '):
                formatted_lines.append(f'<h2 style="font-size:18px; color:#555555; line-height:1.3; text-align:center; margin:0 0 1em 0;">{line[3:]}</h2>')
            elif line.startswith('### '):
                formatted_lines.append(f'<h3 style="font-size:16px; color:#2c3e50; line-height:1.5; margin:2em 0 0.8em;">{line[4:]}</h3>')
            elif line.startswith('#### '):
                formatted_lines.append(f'<h4 style="font-size:16px; color:#e74c3c; line-height:1.5; margin:1.5em 0 0.8em;">{line[5:]}</h4>')
            elif line.startswith('- '):
                formatted_lines.append(f'<li>{line[2:]}</li>')
            else:
                if line.strip() and not any(formatted_lines[-1].startswith(tag) for tag in ['<li>', '<ul>']) if formatted_lines else True:
                    formatted_lines.append(f'<p style="font-size:16px; color:#333333; line-height:1.75; letter-spacing:0.5px; margin:0 0 1em 0;">{line}</p>')
                else:
                    formatted_lines.append(line)
        
        # Handle lists
        final_content = []
        in_list = False
        for line in formatted_lines:
            if line.startswith('<li>'):
                if not in_list:
                    final_content.append('<ul style="font-size:16px; color:#333333; line-height:1.75; letter-spacing:0.5px; margin:0 0 1em 0;">')
                    in_list = True
                final_content.append(line)
            elif in_list and not line.startswith('<li>'):
                final_content.append('</ul>')
                in_list = False
                final_content.append(line)
            else:
                final_content.append(line)
        
        if in_list:
            final_content.append('</ul>')
        
        return '\n'.join(final_content)

    def publish_to_draft(self, title, summary, content, cover_media_id=None):
        """Publish article to WeChat draft box"""
        if not self.access_token:
            self.get_access_token()
        
        article = {
            "title": title,
            "digest": summary,
            "content": content,
            "content_source_url": "",
            "show_cover_pic": 1 if cover_media_id else 0
        }
        
        if cover_media_id:
            article["thumb_media_id"] = cover_media_id
        
        url = f"https://api.weixin.qq.com/cgi-bin/draft/add?access_token={self.access_token}"
        headers = {'Content-Type': 'application/json; charset=utf-8'}
        response = requests.post(url, headers=headers, data=json.dumps({"articles": [article]}, ensure_ascii=False).encode('utf-8'))
        
        data = response.json()
        if 'media_id' not in data:
            raise Exception(f"Failed to publish draft: {data}")
        
        draft_url = f"https://mp.weixin.qq.com/cgi-bin/appmsg?media_id={data['media_id']}"
        return draft_url

def main():
    parser = argparse.ArgumentParser(description='Publish article to WeChat Official Account with AI cover')
    parser.add_argument('--title', required=True, help='Article title')
    parser.add_argument('--markdown', required=True, help='Path to markdown file')
    parser.add_argument('--prompt', help='AI image generation prompt (auto-generated if not provided)')
    parser.add_argument('--model', default='z-image-turbo', choices=['z-image-turbo', 'qwen-image-plus', 'qwen-image-max'], help='AI model to use')
    parser.add_argument('--summary', help='Custom article summary (auto-generated if not provided)')
    parser.add_argument('--no-cover', action='store_true', help='Skip AI cover generation')
    
    args = parser.parse_args()
    
    try:
        # Initialize publisher
        publisher = WeChatDraftPublisher()
        
        # Read markdown content
        with open(args.markdown, 'r', encoding='utf-8') as f:
            markdown_content = f.read()
        
        # Generate summary if not provided
        if not args.summary:
            # Extract first paragraph or first few sentences
            lines = markdown_content.split('\n')
            summary_lines = []
            for line in lines[1:]:  # Skip title
                if line.strip() and not line.startswith('#'):
                    summary_lines.append(line)
                    if len(' '.join(summary_lines)) > 100:
                        break
            args.summary = ' '.join(summary_lines)[:120] + '...'
        
        # Generate AI cover if requested
        cover_media_id = None
        if not args.no_cover:
            # Generate prompt if not provided
            if not args.prompt:
                args.prompt = f"{args.title}，专业公众号封面图，简洁现代风格，适合健康主题"
            
            # Generate AI cover image
            image_url = publisher.generate_ai_cover_image(args.prompt, args.model)
            
            # Download and upload image
            temp_image_path = "/tmp/wechat_ai_cover.jpg"
            publisher.download_image(image_url, temp_image_path)
            cover_media_id = publisher.upload_permanent_media(temp_image_path, publisher.get_access_token())
        
        # Convert markdown to HTML
        html_content = publisher.format_markdown_to_html(markdown_content)
        
        # Publish to draft
        draft_url = publisher.publish_to_draft(args.title, args.summary, html_content, cover_media_id)
        
        print(f"🎉 SUCCESS! Article published to draft!")
        print(f"🔗 Draft URL: {draft_url}")
        print(f"📝 Title: {args.title}")
        print(f"📋 Summary: {args.summary}")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()