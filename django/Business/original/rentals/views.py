from django.contrib import messages
from django.shortcuts import redirect, render
from .models import Booking, Package, Review, Service


def home(request):
    if request.method == 'POST':
        Booking.objects.create(
            name=request.POST.get('name', ''),
            email=request.POST.get('email', ''),
            phone=request.POST.get('phone', ''),
            message=request.POST.get('message', ''),
        )
        messages.success(request, 'Booking sent successfully!')
        return redirect('/#contact')

    data = {
        'services': Service.objects.all(),
        'packages': Package.objects.all(),
        'reviews': Review.objects.all(),
    }
    return render(request, 'rentals/index.html', data)
