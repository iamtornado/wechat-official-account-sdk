"""Markdown to WeChat HTML converter."""

import re
import markdown
from markdown.extensions import codehilite
from bs4 import BeautifulSoup, NavigableString
import frontmatter
from pathlib import Path
from typing import Dict, Optional, Tuple, Any
import cssutils
from cssutils import css
import logging
from .themes import Theme, get_theme

# Suppress cssutils logs (including validation errors)
cssutils.log.setLevel(logging.CRITICAL)
try:
    # Keep properties even if cssutils thinks they're invalid (e.g., flex)
    cssutils.ser.prefs.keepAllProperties = True
except Exception:
    pass

class MarkdownConverter:
    """Converts Markdown to WeChat-compatible HTML with theme support."""
    
    def __init__(self):
        """Initialize the converter."""
        self._setup_markdown()
        self._module_dir = Path(__file__).parent
        
    def _setup_markdown(self):
        """Setup the markdown processor with extensions."""
        self.md = markdown.Markdown(
            extensions=[
                'codehilite',
                'fenced_code',
                'tables',
                'toc',
                'attr_list',
                'def_list',
                'footnotes',
                'md_in_html',
                'nl2br',
                'sane_lists'
            ],
            extension_configs={
                'codehilite': {
                    'css_class': 'highlight',
                    'use_pygments': True,
                    'pygments_style': 'default',
                    'noclasses': False,
                    'linenos': False
                }
            }
        )
    
    def parse_frontmatter(self, content: str) -> Tuple[Dict[str, Any], str]:
        """Parse frontmatter from markdown content."""
        try:
            post = frontmatter.loads(content)
            return post.metadata, post.content
        except Exception:
            # If no frontmatter, return empty metadata and original content
            return {}, content
    
    def convert_markdown_to_html(self, markdown_content: str) -> str:
        """Convert markdown to HTML."""
        return self.md.convert(markdown_content)
    
    def _replace_css_variables(self, css_content: str) -> str:
        """Replace CSS variables with their values."""
        # Define default font families
        serif = "ui-serif, Georgia, Cambria, 'Noto Serif', 'Times New Roman', serif"
        sans_serif = "ui-sans-serif, system-ui, 'Apple Color Emoji', 'Segoe UI', 'Segoe UI Symbol', 'Noto Sans', 'Roboto', sans-serif"
        monospace = "ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, 'Liberation Mono', 'Roboto Mono', 'Courier New', 'Microsoft YaHei', monospace"
        
        # Extract CSS variables
        variables = {}
        
        # Find variable definitions
        var_pattern = r'--([a-zA-Z0-9\-]+):\s*([^;()]*\((?:[^()]*|\([^()]*\))*\)[^;()]*|[^;]+);'
        matches = re.findall(var_pattern, css_content)
        
        for var_name, var_value in matches:
            variables[var_name] = var_value.strip().replace('\n', '')
        
        # Set default fonts if not defined
        if 'sans-serif-font' not in variables:
            variables['sans-serif-font'] = sans_serif
        if 'monospace-font' not in variables:
            variables['monospace-font'] = monospace
        if 'serif-font' not in variables:
            variables['serif-font'] = serif
        
        # Resolve variable references recursively
        def resolve_variable(value: str, resolved_vars: set = None) -> str:
            if resolved_vars is None:
                resolved_vars = set()
            
            if value in resolved_vars:
                return value  # Avoid infinite recursion
                
            resolved_vars.add(value)
            
            # Find var() references
            var_ref_pattern = r'var\(--([a-zA-Z0-9\-]+)\)'
            def replace_var(match):
                var_name = match.group(1)
                if var_name in variables:
                    return resolve_variable(variables[var_name], resolved_vars.copy())
                return match.group(0)  # Keep original if not found
            
            return re.sub(var_ref_pattern, replace_var, value)
        
        # Resolve all variables
        for var_name in variables:
            variables[var_name] = resolve_variable(variables[var_name])
        
        # Replace var() references in CSS
        def replace_var_usage(match):
            var_name = match.group(1)
            return variables.get(var_name, match.group(0))
        
        css_content = re.sub(r'var\(--([a-zA-Z0-9\-]+)\)', replace_var_usage, css_content)
        
        # Remove :root blocks
        css_content = re.sub(r':root\s*\{[^}]*\}', '', css_content)
        
        return css_content
    
    def _load_highlight_css(self) -> str:
        """Load syntax highlighting CSS."""
        highlight_path = self._module_dir / "highlight_styles" / "solarized-light.min.css"
        try:
            with open(highlight_path, 'r', encoding='utf-8') as f:
                return f.read()
        except FileNotFoundError:
            return ""
    
    def _load_mac_style_css(self) -> str:
        """Load mac style CSS for code blocks."""
        mac_style_path = self._module_dir / "mac_style.css"
        try:
            with open(mac_style_path, 'r', encoding='utf-8') as f:
                return f.read()
        except FileNotFoundError:
            return ""
    
    def _apply_css_to_html(self, html: str, theme_css: str, highlight_css: str, mac_style_css: str) -> str:
        """Apply CSS styles to HTML elements."""
        # Combine all CSS
        combined_css = theme_css + '\n' + highlight_css + '\n' + mac_style_css
        
        # Parse CSS
        try:
            sheet = cssutils.parseString(combined_css)
        except Exception as e:
            print(f"Warning: CSS parsing failed: {e}")
            sheet = cssutils.css.CSSStyleSheet()
        
        # Parse HTML
        soup = BeautifulSoup(html, 'html.parser')
        
        # Wrap content in wenyan container
        wenyan_section = soup.new_tag('section', id='wenyan')
        wenyan_section['data-provider'] = 'WenYan'
        
        # Move all content into wenyan section
        for element in list(soup.children):
            if element.name:  # Only move tag elements, not text nodes
                wenyan_section.append(element.extract())
        
        soup.append(wenyan_section)
        
        # Apply CSS rules to elements
        for rule in sheet:
            if not hasattr(rule, 'selectorText') or not hasattr(rule, 'style'):
                continue
                
            selector = rule.selectorText
            if not selector:
                continue
            
            # Handle #wenyan selector specifically
            if selector == '#wenyan':
                for prop in rule.style:
                    wenyan_section[f'style'] = wenyan_section.get('style', '') + f'{prop.name}: {prop.value}; '
                continue
            
            # Remove #wenyan prefix for element selection
            if selector.startswith('#wenyan '):
                element_selector = selector[8:]  # Remove '#wenyan '
            else:
                element_selector = selector
            
            # Handle pseudo-elements separately
            if '::before' in element_selector or '::after' in element_selector:
                self._handle_pseudo_elements(soup, selector, rule.style)
                continue
            
            try:
                # Find matching elements
                elements = soup.select(element_selector)
                
                for element in elements:
                    style_attr = element.get('style', '')
                    
                    # Add CSS properties to style attribute
                    for prop in rule.style:
                        style_attr += f'{prop.name}: {prop.value}; '
                    
                    element['style'] = style_attr
                    
            except Exception as e:
                # Skip invalid selectors
                continue
        
        # Handle code blocks - replace newlines with <br> and spaces with &nbsp;
        for code_block in soup.find_all('code'):
            if code_block.parent and code_block.parent.name == 'pre':
                # This is a code block, not inline code
                code_content = code_block.get_text()
                # Replace newlines with <br> and preserve spaces
                formatted_content = code_content.replace('\n', '<br>').replace(' ', '&nbsp;')
                code_block.clear()
                code_block.append(BeautifulSoup(formatted_content, 'html.parser'))
        
        return str(soup)
    
    def _handle_pseudo_elements(self, soup: BeautifulSoup, selector: str, style: Any):
        """Handle CSS pseudo-elements by converting them to real elements."""
        # Extract the base selector and pseudo-element type
        if '::before' in selector:
            base_selector = selector.split('::before')[0].replace('#wenyan ', '')
            pseudo_type = 'before'
        elif '::after' in selector:
            base_selector = selector.split('::after')[0].replace('#wenyan ', '')
            pseudo_type = 'after'
        else:
            return
        
        try:
            elements = soup.select(base_selector)
        except:
            return
        
        for element in elements:
            # Create a span for the pseudo-element
            pseudo_span = soup.new_tag('section')
            
            # Apply styles
            style_attr = ''
            content_value = ''
            
            for prop in style:
                if prop.name == 'content':
                    content_value = prop.value.strip('"\'')
                else:
                    style_attr += f'{prop.name}: {prop.value}; '
            
            # Handle background images in content
            if 'url(' in content_value:
                if 'data:image/svg+xml' in content_value:
                    # Extract SVG content
                    svg_match = re.search(r'data:image/svg\+xml;utf8,(.+)', content_value)
                    if svg_match:
                        import urllib.parse
                        svg_content = urllib.parse.unquote(svg_match.group(1))
                        pseudo_span.append(BeautifulSoup(svg_content, 'html.parser'))
                else:
                    pseudo_span.string = content_value
            else:
                pseudo_span.string = content_value
            
            pseudo_span['style'] = style_attr
            
            # Insert the pseudo-element
            if pseudo_type == 'before':
                element.insert(0, pseudo_span)
            else:  # after
                element.append(pseudo_span)
    
    def convert(self, content: str, theme_id: str = "default") -> Tuple[str, Dict[str, Any]]:
        """
        Convert markdown content to WeChat-compatible HTML.
        
        Args:
            content: Markdown content with optional frontmatter
            theme_id: Theme ID to use for styling
            
        Returns:
            Tuple of (html_content, metadata)
        """
        # Parse frontmatter
        metadata, markdown_body = self.parse_frontmatter(content)
        
        # Add description to body if present
        if 'description' in metadata:
            markdown_body = f"> {metadata['description']}\n\n{markdown_body}"
        
        # Convert markdown to HTML
        html = self.convert_markdown_to_html(markdown_body)
        
        # Load theme
        theme = get_theme(theme_id)
        theme_css = theme.load_css()
        
        # Replace CSS variables
        theme_css = self._replace_css_variables(theme_css)
        
        # Load additional CSS
        highlight_css = self._load_highlight_css()
        mac_style_css = self._load_mac_style_css()
        
        # Apply CSS to HTML
        final_html = self._apply_css_to_html(html, theme_css, highlight_css, mac_style_css)
        
        return final_html, metadata