from django import template

register = template.Library()

# Currency symbol mapping
CURRENCY_SYMBOLS = {
    "INR": "₹",
    "USD": "$",
    "EUR": "€",
    "GBP": "£",
    "JPY": "¥",
    "AUD": "$",
    "CAD": "$",
    "SGD": "$",
    "HKD": "$",
    "CNY": "¥",
    "KRW": "₩",
    "BRL": "R$",
    "MXN": "$",
    "ZAR": "R",
    "SEK": "kr",
    "NOK": "kr",
    "CHF": "CHF",
    "NZD": "$",
    "MYR": "RM",
    "PHP": "₱",
    "THB": "฿",
    "IDR": "Rp",
    "VND": "₫",
    "PKR": "₨",
}


@register.filter
def currency(value, currency_code="USD"):
    """Format value as currency with proper symbol"""
    try:
        # Get symbol for the currency, default to dollar sign
        symbol = CURRENCY_SYMBOLS.get(currency_code, "$")
        return f"{symbol}{value:,.2f}"
    except (ValueError, TypeError):
        symbol = CURRENCY_SYMBOLS.get(currency_code, "$")
        return f"{symbol}0.00"


@register.filter
def currency_symbol(currency_code):
    """Get currency symbol for a given code"""
    return CURRENCY_SYMBOLS.get(currency_code, "$")


@register.filter
def multiply(value, arg):
    """Multiply value by argument"""
    try:
        return float(value) * float(arg)
    except (ValueError, TypeError):
        return 0


@register.filter
def percentage(value, total):
    """Calculate percentage"""
    try:
        if total == 0:
            return 0
        return (float(value) / float(total)) * 100
    except (ValueError, TypeError):
        return 0


@register.filter
def split(value, delimiter=","):
    """Split a string by delimiter — used for quick-pick chips in forms"""
    return value.split(delimiter)

