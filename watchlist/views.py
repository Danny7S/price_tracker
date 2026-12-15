from django.shortcuts import render
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import ListView
from django.views.generic import CreateView
from django.views.generic import UpdateView
from django.views.generic import DeleteView
from watchlist.models import Watchlist
from watchlist.forms import WatchlistForm
# Create your views here.





class WatchlistListView(LoginRequiredMixin, ListView):
    model = Watchlist
    template_name = 'watchlist/watchlist_list.html'
    context_object_name = 'watchlists'

    def get_queryset(self):
        return Watchlist.objects.filter(
            owner=self.request.user
        ).prefetch_related('products')


class WatchlistCreateView(LoginRequiredMixin, CreateView):
    model = Watchlist
    form_class = WatchlistForm
    template_name = 'watchlist/watchlist_form.html'
    success_url = reverse_lazy('watchlist_list')

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)


class WatchlistEditView(LoginRequiredMixin, UpdateView):
    model = Watchlist
    form_class = WatchlistForm
    template_name = 'watchlist/watchlist_form.html'
    success_url = reverse_lazy('watchlist_list')

    def get_queryset(self):
        return Watchlist.objects.filter(
            owner=self.request.user
        )


class WatchlistDeleteView(LoginRequiredMixin, DeleteView):
    model = Watchlist
    template_name = 'watchlist/watchlist_delete.html'
    success_url = reverse_lazy('watchlist_list')

    def get_queryset(self):
        return Watchlist.objects.filter(
            owner=self.request.user
        )