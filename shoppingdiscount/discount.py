# Global constant
TAX_RATE = 0.13


def apply_discount(price, percent):
    """Returns the price after applying discount."""

    discount_amount = price * (percent / 100)
    discounted_price = price - discount_amount

    return discounted_price


def apply_tax(price):
    """Returns the price after adding 13% VAT."""

    tax_amount = price * TAX_RATE
    final_amount = price + tax_amount

    return final_amount


def final_price(price, discount_pct):
    """Applies discount first, then tax."""

    discounted_price = apply_discount(price, discount_pct)
    final_amount = apply_tax(discounted_price)

    return final_amount