from django.urls import path

from watchlist.views import (
    WatchlistListView,
    WatchlistCreateView,
    WatchlistEditView,
    WatchlistDeleteView,
)

urlpatterns = [
    path('', WatchlistListView.as_view(), name='watchlist_list'),
    path('add/', WatchlistCreateView.as_view(), name='watchlist_create'),
    path('<int:pk>/edit/', WatchlistEditView.as_view(), name='watchlist_edit'),
    path('<int:pk>/delete/', WatchlistDeleteView.as_view(), name='watchlist_delete'),
]