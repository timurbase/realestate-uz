from django import template

register = template.Library()


@register.filter
def format_price(value):
    """Narxni formatlash: 5000000 -> 5.0 mln"""
    try:
        value = float(value)
        if value >= 1_000_000_000:
            return f"{value/1_000_000_000:.1f} mlrd"
        elif value >= 1_000_000:
            return f"{value/1_000_000:.1f} mln"
        else:
            return f"{value:,.0f}".replace(',', ' ')
    except (ValueError, TypeError):
        return str(value)


@register.filter
def format_number(value):
    """Sonni bo'shliq bilan formatlash"""
    try:
        return f"{float(value):,.0f}".replace(',', ' ')
    except (ValueError, TypeError):
        return str(value)


@register.filter
def abs_value(value):
    """Absolut qiymat"""
    try:
        return abs(float(value))
    except (ValueError, TypeError):
        return value


@register.filter
def multiply(value, arg):
    """Ko'paytirish"""
    try:
        return float(value) * float(arg)
    except (ValueError, TypeError):
        return value


@register.filter
def percentage(value, total):
    """Foiz hisoblash"""
    try:
        return round((float(value) / float(total)) * 100, 1)
    except (ValueError, TypeError, ZeroDivisionError):
        return 0
