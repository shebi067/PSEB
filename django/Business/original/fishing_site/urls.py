from django.contrib import admin
from django.urls import include, path

admin.site.site_header = 'Sutlej Fishing Admin'
admin.site.site_title = 'Fishing Admin'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('rentals.urls')),
]
