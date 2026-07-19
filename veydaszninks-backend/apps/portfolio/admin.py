from django.contrib import admin
from .models import PortfolioItem

class PortfolioItemAdmin(admin.ModelAdmin):
    list_display = ('title', 'artist', 'created_at')
    search_fields = ('title', 'artist__name')
    list_filter = ('artist',)

admin.site.register(PortfolioItem, PortfolioItemAdmin)