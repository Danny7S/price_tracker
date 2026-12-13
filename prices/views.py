from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView,ListView,UpdateView,DeleteView

from prices.models import StorePrice
from prices.forms import StorePriceForm
from accounts.mixins import OwnerCreateMixin, OwnerRequiredMixin




# Create your views here.
class StorePriceListView(ListView):
    model = StorePrice
    template_name = 'prices/price_list.html'
    context_object_name = 'prices'

class StorePriceCreateView(OwnerCreateMixin,CreateView):
    model = StorePrice
    form_class = StorePriceForm
    template_name = 'prices/price_add_form.html'
    success_url = reverse_lazy('price_list')
    permission_required = 'prices.add_storeprice'

class StorePriceEditView(OwnerRequiredMixin,UpdateView):
    model = StorePrice
    form_class = StorePriceForm
    template_name = 'prices/price_edit_form.html'
    success_url = reverse_lazy('price_list')
    permission_required = 'prices.change_storeprice'


class StorePriceDeleteView(OwnerRequiredMixin,DeleteView):
    model = StorePrice
    template_name = 'prices/price_delete_form.html'
    success_url = reverse_lazy('price_list')
    permission_required = 'prices.delete_storeprice'