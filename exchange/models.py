from django.db import models


class Conversion(models.Model):

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    from_currency = models.CharField(
        max_length=3
    )

    to_currency = models.CharField(
        max_length=3
    )

    exchange_rate = models.DecimalField(
        max_digits=10,
        decimal_places=6
    )

    converted_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return (
            f"{self.amount} "
            f"{self.from_currency} → "
            f"{self.to_currency}"
        )