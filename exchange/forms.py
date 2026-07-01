from django import forms

CURRENCY_CHOICES = [
    ("USD", "US Dollar"),
    ("EUR", "Euro"),
    ("GBP", "British Pound"),
    ("JPY", "Japanese Yen"),
]


class CurrencyExchangeForm(forms.Form):
    amount = forms.DecimalField(
        min_value=0.01,
        decimal_places=2,
        max_digits=10,
        label="Amount"
    )

    from_currency = forms.ChoiceField(
        choices=CURRENCY_CHOICES,
        label="From"
    )

    to_currency = forms.ChoiceField(
        choices=CURRENCY_CHOICES,
        label="To"
    )