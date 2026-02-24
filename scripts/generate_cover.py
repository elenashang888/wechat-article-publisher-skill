#!/usr/bin/env python3
"""
AI Cover Image Generator for WeChat Articles
Generates custom cover images using DashScope AI models
"""

import os
import json
import requests
import argparse
import time
from pathlib import Path

class AICoverGenerator:
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "https://dashscope.aliyuncs.com/api/v1"
        
    def create_image_task(self, prompt, model="z-image-turbo", size="1024*1024"):
        """Create AI image generation task"""
        url = f"{self.base_url}/services/aigc/text2image/image-synthesis"
        
        headers = {
            'Authorization': f'Bearer {self.api_key}',
            'Content-Type': 'application/json',
            'X-DashScope-Async': 'enable'
        }
        
        payload = {
            "model": model,
            "input": {
                "prompt": prompt
            },
            "parameters": {
                "size": size,
                "n": 1
            }
        }
        
        response = requests.post(url, headers=headers, json=payload)
        return response.json()
    
    def get_task_result(self, task_id, max_retries=30, delay=5):
        """Get AI image generation task result"""
        url = f"{self.base_url}/tasks/{task_id}"
        headers = {'Authorization': f'Bearer {self.api_key}'}
        
        for attempt in range(max_retries):
            response = requests.get(url, headers=headers)
            result = response.json()
            
            if result['output']['task_status'] == 'SUCCEEDED':
                return result['output']['results'][0]['url']
            elif result['output']['task_status'] in ['FAILED', 'CANCELED']:
                raise Exception(f"Task failed: {result.get('message', 'Unknown error')}")
            
            print(f"⏳ Waiting for image generation... (attempt {attempt + 1}/{max_retries})")
            time.sleep(delay)
        
        raise Exception("Image generation timeout")
    
    def download_image(self, image_url, output_path):
        """Download generated image"""
        response = requests.get(image_url)
        with open(output_path, 'wb') as f:
            f.write(response.content)
        return output_path

def main():
    parser = argparse.ArgumentParser(description='Generate AI cover image for WeChat articles')
    parser.add_argument('--prompt', required=True, help='Image generation prompt')
    parser.add_argument('--model', default='z-image-turbo', 
                       choices=['z-image-turbo', 'qwen-image-plus', 'qwen-image-max'],
                       help='AI model to use')
    parser.add_argument('--size', default='1024*1024', help='Image size')
    parser.add_argument('--output', default='/tmp/ai_cover.png', help='Output image path')
    parser.add_argument('--api-key', help='DashScope API key (optional, uses env var)')
    
    args = parser.parse_args()
    
    # Get API key from argument or environment
    api_key = args.api_key or os.getenv('DASHSCOPE_API_KEY')
    if not api_key:
        raise ValueError("DASHSCOPE_API_KEY environment variable or --api-key argument is required")
    
    try:
        generator = AICoverGenerator(api_key)
        
        print(f"🎨 Creating AI cover image...")
        print(f"📝 Prompt: {args.prompt}")
        print(f"🤖 Model: {args.model}")
        
        # Create image generation task
        task_response = generator.create_image_task(args.prompt, args.model, args.size)
        if 'task_id' not in task_response.get('output', {}):
            raise Exception(f"Failed to create task: {task_response}")
        
        task_id = task_response['output']['task_id']
        print(f"✅ Task created successfully, task_id: {task_id}")
        
        # Wait for completion and get result
        image_url = generator.get_task_result(task_id)
        print(f"✅ Image generated successfully!")
        print(f"🖼️ Image URL: {image_url}")
        
        # Download image
        output_path = generator.download_image(image_url, args.output)
        print(f"💾 Image saved to: {output_path}")
        
        return output_path
        
    except Exception as e:
        print(f"❌ Error: {e}")
        exit(1)

if __name__ == "__main__":
    main()