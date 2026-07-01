from django.shortcuts import render
from .forms import CurrencyExchangeForm
from .utils import convert_currency
from .models import Conversion

# Create your views here.

def home(request):
    result = None
    if request.method == "POST":
        form = CurrencyExchangeForm(request.POST)
        
        if form.is_valid():
            amount = form.cleaned_data["amount"]
            from_currency = form.cleaned_data["from_currency"]
            to_currency = form.cleaned_data["to_currency"]
            rate, converted_amount = convert_currency(amount, from_currency, to_currency)
            Conversion.objects.create(
                amount=amount,
                from_currency=from_currency,
                to_currency=to_currency,
                exchange_rate=rate,
                converted_amount=converted_amount,
            )
            result = (f"{amount} {from_currency} = " f"{converted_amount:.2f} {to_currency}")
    else:
        form = CurrencyExchangeForm()
    
    context = {
        "title": "Currency Exchange Service",
        "message": "Welcome! Convert currencies easily with Django.",
        "developer": "Myint Mon",
        "year": 2026,
        "form": form,
        "result": result,
    }
    return render(request, "home.html", context)