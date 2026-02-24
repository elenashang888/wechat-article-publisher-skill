#!/usr/bin/env python3
"""
Markdown to WeChat HTML Formatter
Converts Markdown to WeChat-optimized HTML with proper styling
"""

import re
import argparse
from pathlib import Path

class WeChatHTMLFormatter:
    def __init__(self):
        self.title = ""
        self.summary = ""
        
    def extract_title_and_summary(self, markdown_content):
        """Extract title and generate summary from markdown"""
        lines = markdown_content.split('\n')
        
        # Extract title (first line starting with #)
        for line in lines:
            if line.startswith('# '):
                self.title = line[2:].strip()
                break
        
        # Generate summary from first paragraph after title
        content_lines = []
        after_title = False
        for line in lines:
            if line.startswith('# '):
                after_title = True
                continue
            if after_title and line.strip():
                content_lines.append(line.strip())
                if len(content_lines) >= 2:  # Take first 2 non-empty lines
                    break
        
        self.summary = ' '.join(content_lines)[:120] + "..."
        return self.title, self.summary
    
    def format_html(self, markdown_content):
        """Convert markdown to WeChat-optimized HTML"""
        # Extract title and summary
        title, summary = self.extract_title_and_summary(markdown_content)
        
        # Remove title line from content
        lines = markdown_content.split('\n')
        content_lines = []
        skip_title = True
        for line in lines:
            if skip_title and line.startswith('# '):
                skip_title = False
                continue
            content_lines.append(line)
        
        content = '\n'.join(content_lines)
        
        # Convert markdown elements to HTML with proper styling
        html_content = self.markdown_to_html(content)
        
        return title, summary, html_content
    
    def markdown_to_html(self, markdown_text):
        """Convert basic markdown to styled HTML"""
        html = markdown_text
        
        # Handle headers
        html = re.sub(r'^### (.+)$', r'<h3 style="font-size:16px; color:#2c3e50; line-height:1.5; margin:2em 0 0.8em;">\1</h3>', html, flags=re.MULTILINE)
        html = re.sub(r'^## (.+)$', r'<h2 style="font-size:18px; color:#555555; line-height:1.3; margin:1.5em 0 1em 0;">\1</h2>', html, flags=re.MULTILINE)
        html = re.sub(r'^# (.+)$', r'<h1 style="font-size:24px; color:#2c3e50; line-height:1.2; letter-spacing:1px; text-align:center; margin:0.5em 0;">\1</h1>', html, flags=re.MULTILINE)
        
        # Handle bold and italic
        html = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', html)
        html = re.sub(r'\*(.+?)\*', r'<em>\1</em>', html)
        
        # Handle blockquotes
        html = re.sub(r'^> (.+)$', r'<blockquote style="font-size:16px; color:#1e88e5; line-height:1.75; letter-spacing:0.5px; margin:1.5em 0; padding:0 1em; border-left:4px solid #1e88e5;">\1</blockquote>', html, flags=re.MULTILINE)
        
        # Handle lists
        html = re.sub(r'^(\d+)\. (.+)$', r'<li style="font-size:16px; color:#333333; line-height:1.75; letter-spacing:0.5px; margin:0 0 0.5em 1.5em;">\2</li>', html, flags=re.MULTILINE)
        html = re.sub(r'^- (.+)$', r'<li style="font-size:16px; color:#333333; line-height:1.75; letter-spacing:0.5px; margin:0 0 0.5em 1.5em;">\1</li>', html, flags=re.MULTILINE)
        
        # Wrap lists in ul/ol tags
        html = re.sub(r'(<li.*?</li>)', r'<ul style="font-size:16px; color:#333333; line-height:1.75; letter-spacing:0.5px; margin:0 0 1em 0;">\1</ul>', html, flags=re.DOTALL)
        
        # Handle paragraphs
        paragraphs = []
        current_para = []
        
        for line in html.split('\n'):
            line = line.strip()
            if line and not line.startswith('<'):
                current_para.append(line)
            else:
                if current_para:
                    para_text = ' '.join(current_para)
                    if para_text:
                        paragraphs.append(f'<p style="font-size:16px; color:#333333; line-height:1.75; letter-spacing:0.5px; margin:0 0 1em 0;">{para_text}</p>')
                    current_para = []
                if line:
                    paragraphs.append(line)
        
        if current_para:
            para_text = ' '.join(current_para)
            if para_text:
                paragraphs.append(f'<p style="font-size:16px; color:#333333; line-height:1.75; letter-spacing:0.5px; margin:0 0 1em 0;">{para_text}</p>')
        
        return '\n'.join(paragraphs)

def main():
    parser = argparse.ArgumentParser(description='Convert Markdown to WeChat HTML')
    parser.add_argument('--input', required=True, help='Input markdown file')
    parser.add_argument('--output', required=True, help='Output HTML file')
    
    args = parser.parse_args()
    
    # Read input file
    with open(args.input, 'r', encoding='utf-8') as f:
        markdown_content = f.read()
    
    # Format HTML
    formatter = WeChatHTMLFormatter()
    title, summary, html_content = formatter.format_html(markdown_content)
    
    # Write output file
    with open(args.output, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print(f"✅ Markdown converted to WeChat HTML!")
    print(f"📝 Title: {title}")
    print(f"📋 Summary: {summary}")
    print(f"💾 Output saved to: {args.output}")

if __name__ == "__main__":
    main()