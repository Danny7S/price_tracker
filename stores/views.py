from django.shortcuts import render
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Store
from .forms import StoreForm
from accounts.mixins import OwnerCreateMixin, OwnerRequiredMixin
from accounts.mixins import ProtectedDeleteMixin
class StoreListView(ListView):
    model = Store
    template_name = 'stores/store_list.html'
    context_object_name = 'stores'

class StoreCreateView(OwnerCreateMixin,CreateView):
    model = Store
    form_class = StoreForm
    template_name = 'stores/store_add_form.html'
    success_url = reverse_lazy('store_list')
    permission_required = 'stores.add_store'
class StoreUpdateView(OwnerRequiredMixin,UpdateView):
    model = Store
    form_class = StoreForm
    template_name = 'stores/store_edit_form.html'
    success_url = reverse_lazy('store_list')
    permission_required = 'stores.change_store'

class StoreDeleteView(ProtectedDeleteMixin, OwnerRequiredMixin, DeleteView):
    model = Store
    template_name = ('stores/store_delete_form.html')
    success_url = reverse_lazy('store_list')
    permission_required = 'stores.delete_store'

