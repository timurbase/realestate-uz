def format_price(value):
    """Narxni formatlash: 5000000 -> 5 000 000"""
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


def format_number(value):
    """Sonni formatlash: 5000000 -> 5 000 000"""
    try:
        return f"{float(value):,.0f}".replace(',', ' ')
    except (ValueError, TypeError):
        return str(value)


def get_trend_emoji(change_percent):
    """O'sish/tushish emojisi"""
    if change_percent > 5:
        return '🔥'
    elif change_percent > 0:
        return '📈'
    elif change_percent == 0:
        return '➡️'
    else:
        return '📉'
