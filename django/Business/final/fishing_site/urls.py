from django.contrib import admin
from django.urls import include, path

admin.site.site_header = 'Sutlej Fishing Rentals Admin'
admin.site.site_title = 'Sutlej Fishing Admin'
admin.site.index_title = 'Manage Rentals, Packages, Reviews & Bookings'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('rentals.urls')),
]
