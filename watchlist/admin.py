from django.contrib import admin
from watchlist.models import Watchlist

# Register your models here.


@admin.register(Watchlist)
class WatchlistAdmin(admin.ModelAdmin):
    list_display = ['name', 'owner', 'created_at']
    search_fields = ['name', 'owner__username']
    filter_horizontal = ['products']