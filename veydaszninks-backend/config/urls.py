from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('artists/', include('apps.artists.urls')),
    path('bookings/', include('apps.bookings.urls')),
    path('portfolio/', include('apps.portfolio.urls')),
]