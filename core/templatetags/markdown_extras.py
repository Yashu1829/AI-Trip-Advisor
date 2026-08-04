from django import template
import markdown
from django.utils.safestring import mark_safe
from django.conf import settings

register = template.Library()

@register.filter(name='markdown')
def markdown_format(text):
    if not text:
        return ""
    extensions = getattr(settings, 'MARKDOWN_EXTENSIONS', ['extra', 'codehilite'])
    extension_configs = getattr(settings, 'MARKDOWN_EXTENSION_CONFIGS', {})
    return mark_safe(markdown.markdown(text, extensions=extensions, extension_configs=extension_configs)) 