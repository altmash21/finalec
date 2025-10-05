from django import template

register = template.Library()


@register.filter(name='sub')
def sub(value, arg):
    """Subtract arg from value. Both should be numbers or strings convertible to float."""
    try:
        return float(value) - float(arg)
    except Exception:
        return ''
