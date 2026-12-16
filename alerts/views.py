from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from accounts.mixins import OwnerCreateMixin, OwnerRequiredMixin
from alerts.models import PriceAlert
from alerts.forms import PriceAlertForm
# Create your views here.



class PriceAlertListView(OwnerRequiredMixin, ListView):
    model = PriceAlert
    template_name = 'alerts/alert_list.html'
    context_object_name = 'alerts'
    permission_required = 'alerts.view_pricealert'


class PriceAlertCreateView(OwnerCreateMixin, CreateView):
    model = PriceAlert
    form_class = PriceAlertForm
    template_name = 'alerts/alert_form.html'
    success_url = reverse_lazy('alert_list')
    permission_required = 'alerts.add_pricealert'


class PriceAlertEditView(OwnerRequiredMixin, UpdateView):
    model = PriceAlert
    form_class = PriceAlertForm
    template_name = 'alerts/alert_form.html'
    success_url = reverse_lazy('alert_list')
    permission_required = 'alerts.change_pricealert'

    def form_valid(self, form):
        if form.has_changed():
            form.instance.is_triggered = False

        return super().form_valid(form)


class PriceAlertDeleteView(OwnerRequiredMixin, DeleteView):
    model = PriceAlert
    template_name = 'alerts/alert_delete.html'
    success_url = reverse_lazy('alert_list')
    permission_required = 'alerts.delete_pricealert'