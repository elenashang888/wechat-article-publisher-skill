# WeChat Article Publisher Skill

🚀 **AI-powered WeChat Official Account article publishing with automatic cover image generation**

This skill enables automated publishing of high-quality articles to WeChat Official Account draft box with AI-generated cover images and beautiful HTML formatting.

## ✨ Features

- **AI Cover Image Generation**: Automatically generates professional cover images using Alibaba Cloud Bailian (DashScope) API
- **Beautiful HTML Formatting**: Professional typography, spacing, and styling optimized for WeChat
- **Batch Publishing**: Publish multiple articles with different AI models
- **Error Handling**: Robust error handling and retry mechanisms
- **Easy Configuration**: Simple setup with API keys

## 📋 Prerequisites

- **WeChat Official Account** with API access enabled
- **Alibaba Cloud Bailian (DashScope) API Key** for AI image generation
- **Python 3.6+** with requests library

## ⚙️ Installation

### OpenClaw Integration
```bash
# Clone the skill repository
git clone https://github.com/your-username/wechat-article-publisher-skill.git

# Copy to OpenClaw skills directory
cp -r wechat-article-publisher-skill ~/.openclaw/workspace/skills/
```

### Dependencies
```bash
pip install requests
```

## 🔑 Configuration

Create a `.env` file in your workspace:

```env
# WeChat Official Account credentials
WECHAT_APP_ID=your_wechat_app_id
WECHAT_APP_SECRET=your_wechat_app_secret

# Alibaba Cloud Bailian (DashScope) API Key
DASHSCOPE_API_KEY=sk-your-dashscope-api-key
```

## 🚀 Usage

### Basic Publishing
```python
from scripts.publish_article import publish_article

# Publish with AI-generated cover
publish_article(
    title="Your Article Title",
    content_file="path/to/your/article.md",
    prompt="Cover image description for AI generation"
)
```

### Advanced Options
```python
publish_article(
    title="Advanced Article",
    content_file="article.md",
    prompt="Professional health theme cover",
    model="qwen-image-plus",  # Choose AI model
    summary="Custom article summary"
)
```

## 🎨 Supported AI Models

| Model | Price | Use Case |
|-------|-------|----------|
| `z-image-turbo` | ¥0.1/张 | Fast, cost-effective generation |
| `qwen-image-plus` | ¥0.2/张 | Balanced quality and speed |
| `qwen-image-max` | ¥0.5/张 | Highest quality, detailed images |

## 📄 Example Workflow

1. **Write your article** in Markdown format
2. **Define cover image prompt** describing desired cover
3. **Run the publisher script** with your configuration
4. **Article appears in WeChat draft box** ready for review

## 🛠️ API Reference

### `publish_article()` Function
```python
def publish_article(
    title: str,
    content_file: str, 
    prompt: str,
    model: str = "z-image-turbo",
    summary: str = None,
    env_file: str = ".env"
) -> dict:
    """
    Publish article to WeChat Official Account with AI cover image
    
    Args:
        title: Article title (max 32 characters)
        content_file: Path to Markdown article file
        prompt: AI image generation prompt
        model: AI model to use (default: z-image-turbo)
        summary: Article summary (max 128 characters)
        env_file: Environment file path
        
    Returns:
        dict: Success status and draft URL
    """
```

## 📊 Error Handling

Common errors and solutions:

- **Invalid API Key**: Verify your DashScope API key format (`sk-xxxxxxxx`)
- **Title Too Long**: Keep title under 32 characters
- **Image Generation Failed**: Check prompt quality and model availability
- **WeChat Upload Error**: Ensure WeChat credentials are correct

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [Alibaba Cloud Bailian](https://help.aliyun.com/zh/model-studio/) for AI image generation
- [WeChat Official Account API](https://developers.weixin.qq.com/doc/offiaccount/Getting_Started/Overview.html) for publishing capabilities
- [OpenClaw](https://docs.openclaw.ai) for the amazing agent framework

---

Made with ❤️ for content creators and developers!