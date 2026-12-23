from django.contrib import messages
from django.shortcuts import redirect, render
from .models import Booking, Package, Review, Service


def home(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        phone = request.POST.get('phone', '').strip()
        selected_package = request.POST.get('selected_package', '').strip()
        preferred_date = request.POST.get('preferred_date', '').strip() or None
        message = request.POST.get('message', '').strip()

        if name and email and phone and message:
            Booking.objects.create(
                name=name,
                email=email,
                phone=phone,
                selected_package=selected_package,
                preferred_date=preferred_date,
                message=message,
            )
            messages.success(
                request,
                'Thank you! Your fishing booking request has been saved. Our Bahawalpur team will call you shortly.',
            )
            return redirect('/#contact')
        else:
            messages.error(request, 'Please fill in all required fields before submitting.')

    context = {
        'services': Service.objects.filter(is_active=True),
        'packages': Package.objects.all(),
        'reviews': Review.objects.all(),
    }
    return render(request, 'rentals/index.html', context)
