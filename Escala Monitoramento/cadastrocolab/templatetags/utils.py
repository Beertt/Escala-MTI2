from django import template

register = template.Library()

@register.filter
def dict_get(d, key):
    if isinstance(d, dict):
        return d.get(key, '')
    return ''

@register.filter
def make_key(usuario_id, data):
    return f"{usuario_id}-{data}"
