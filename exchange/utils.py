from decimal import Decimal

EXCHANGE_RATES = {
    ("USD", "EUR"): Decimal("0.92"),
    ("EUR", "USD"): Decimal("1.09"),

    ("USD", "GBP"): Decimal("0.78"),
    ("GBP", "USD"): Decimal("1.28"),

    ("USD", "JPY"): Decimal("145.20"),
    ("JPY", "USD"): Decimal("0.0069"),

    ("EUR", "GBP"): Decimal("0.85"),
    ("GBP", "EUR"): Decimal("1.18"),

    ("EUR", "JPY"): Decimal("158.30"),
    ("JPY", "EUR"): Decimal("0.0063"),

    ("GBP", "JPY"): Decimal("186.00"),
    ("JPY", "GBP"): Decimal("0.0054"),
}

def convert_currency(amount, from_currency, to_currency):

    if from_currency == to_currency:
        return Decimal("1.0"), amount

    rate = EXCHANGE_RATES.get((from_currency, to_currency))

    if rate is None:
        raise ValueError("Exchange rate not found.")

    return rate, amount * rate