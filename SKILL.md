---
name: wechat-article-publisher
description: Publish Markdown/HTML articles to WeChat Official Account drafts with AI-generated cover images via API
author: 招财猫 (OpenClaw)
version: 1.0.0
homepage: https://github.com/your-username/wechat-article-publisher-skill
triggers:
  - "publish to wechat"
  - "wechat draft"
  - "公众号发布"
metadata:
  {
    "clawdbot": {
      "emoji": "📰",
      "requires": {
        "bins": ["python3", "pip"],
        "python": ["requests", "dashscope"]
      },
      "config": {
        "env": {
          "WECHAT_APP_ID": {"description": "WeChat Official Account App ID", "required": true},
          "WECHAT_APP_SECRET": {"description": "WeChat Official Account App Secret", "required": true},
          "DASHSCOPE_API_KEY": {"description": "DashScope API Key for AI image generation", "required": true}
        }
      }
    }
  }
---

# WeChat Article Publisher with AI Cover Generation

Publish Markdown or HTML content to WeChat Official Account drafts with automatically generated AI cover images, using direct API calls for reliable, fast publishing.

## Features

- 📰 **AI Cover Generation**: Automatically generate custom cover images using DashScope AI models
- 🎨 **Beautiful Formatting**: Professional HTML templates with proper styling for WeChat
- ⚡ **Direct API Publishing**: No browser automation, just reliable API calls
- 🔧 **Error Handling**: Comprehensive error handling and retry mechanisms
- 💰 **Cost Optimization**: Smart model selection with rotation strategy
- 📝 **Markdown Support**: Write in Markdown, publish as beautifully formatted HTML

## Prerequisites

### Environment Variables
Set these environment variables or create a `.env` file:

```bash
WECHAT_APP_ID=your_wechat_app_id
WECHAT_APP_SECRET=your_wechat_app_secret  
DASHSCOPE_API_KEY=sk-your-dashscope-api-key
```

### Python Dependencies
```bash
pip install requests dashscope
```

## Installation

### OpenClaw Skill Installation
```bash
# Clone the skill repository
git clone https://github.com/your-username/wechat-article-publisher-skill.git

# Install Python dependencies
pip install -r requirements.txt
```

### ClawHub Installation
```bash
# Coming soon - will be available via ClawHub marketplace
openclaw skills install wechat-article-publisher
```

## Usage

### Basic Article Publishing
```bash
python scripts/publish_article.py \
  --title "Your Article Title" \
  --markdown /path/to/article.md \
  --prompt "AI image generation prompt for cover"
```

### Advanced Options
```bash
python scripts/publish_article.py \
  --title "Your Article Title" \
  --markdown /path/to/article.md \
  --prompt "AI image generation prompt" \
  --model "z-image-turbo" \
  --summary "Custom article summary" \
  --no-cover  # Skip AI cover generation
```

## Scripts

### publish_article.py
Main script for publishing articles with AI cover generation.

**Arguments:**
- `--title`: Article title (required)
- `--markdown`: Path to markdown file (required)  
- `--prompt`: AI image generation prompt (optional, auto-generated if not provided)
- `--model`: AI model to use (default: z-image-turbo)
- `--summary`: Custom article summary (optional, auto-generated if not provided)
- `--no-cover`: Skip AI cover generation and use default

### generate_cover.py
Standalone script for AI cover image generation.

**Arguments:**
- `--prompt`: Image generation prompt (required)
- `--model`: AI model to use (default: z-image-turbo)
- `--size`: Image size (default: 1024x1024)

### format_markdown.py
Convert Markdown to WeChat-optimized HTML.

**Arguments:**
- `--input`: Input markdown file
- `--output`: Output HTML file

## API Reference

### WeChat Official Account API
- **Access Token**: `GET https://api.weixin.qq.com/cgi-bin/token`
- **Upload Media**: `POST https://api.weixin.qq.com/cgi-bin/material/add_material`
- **Create Draft**: `POST https://api.weixin.qq.com/cgi-bin/draft/add`

### DashScope AI Image Generation
- **Create Task**: `POST https://dashscope.aliyuncs.com/api/v1/services/aigc/text2image/image-synthesis`
- **Get Result**: `GET https://dashscope.aliyuncs.com/api/v1/tasks/{task_id}`

## Supported AI Models

| Model | Description | Cost | Use Case |
|-------|-------------|------|----------|
| `z-image-turbo` | Fast, efficient image generation | ¥0.1/张 | Default, cost-effective |
| `qwen-image-plus` | Enhanced quality with text rendering | ¥0.2/张 | Better text in images |
| `qwen-image-max` | Highest quality, realistic images | ¥0.5/张 | Premium quality needs |

## Error Handling

Common error codes and solutions:

- **40007 (invalid media_id)**: Ensure cover images are uploaded as permanent media
- **45003 (title too long)**: Keep titles under 32 characters
- **45004 (summary too long)**: Keep summaries under 128 characters
- **InvalidApiKey**: Verify your DashScope API key format

## Best Practices

1. **Title Length**: Keep under 32 characters for WeChat compatibility
2. **Summary Length**: Keep under 128 characters for optimal display
3. **Image Prompts**: Be specific about style, colors, and content
4. **Model Rotation**: Rotate between models to balance cost and quality
5. **Testing**: Always test with `--no-cover` first to verify content

## Examples

### Simple Publishing
```bash
python scripts/publish_article.py \
  --title "轻断食新手指南" \
  --markdown ./articles/light_fasting_guide.md \
  --prompt "健康轻断食主题，清新简洁风格，浅蓝色背景"
```

### Advanced Publishing with Custom Summary
```bash
python scripts/publish_article.py \
  --title "16:8轻断食科学指南" \
  --markdown ./articles/16_8_guide.md \
  --prompt "16:8轻断食时间表，时钟和健康食物，专业医学风格" \
  --model "qwen-image-plus" \
  --summary "哈佛最新研究揭示16:8轻断食的真实效果"
```

## License

MIT License - see LICENSE file for details.

## Contributing

Contributions are welcome! Please open issues or pull requests on GitHub.

## Support

For support, please open an issue on GitHub or contact the author.