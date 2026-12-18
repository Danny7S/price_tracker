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

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user

        can_manage = (
            user.has_perm('stores.change_store') or
            user.has_perm('stores.delete_store')
        )

        context['show_actions'] = can_manage and (
            self.object_list.exists()
            if user.is_superuser
            else self.object_list.filter(owner_id=user.pk).exists()
        )

        return context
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

