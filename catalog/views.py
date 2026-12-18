from django.shortcuts import render

from prices.models import StorePrice
from .forms import CategoryForm, ProductForm
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from django.urls import reverse_lazy
from .models import Category, Product
from django.db.models import Q
from accounts.mixins import OwnerCreateMixin, OwnerRequiredMixin
from django.contrib.auth.mixins import PermissionRequiredMixin
from accounts.mixins import ProtectedDeleteMixin

def home(request):
    categories = Category.objects.all()

    return render(request, 'home.html', {
        'categories': categories
    })

class CategoryListView(ListView):
    model = Category
    template_name = 'catalog/category_list.html'
    context_object_name = 'categories'

class CategoryCreateView(PermissionRequiredMixin, CreateView):
    model = Category
    form_class = CategoryForm
    template_name = 'catalog/category_form.html'
    success_url = reverse_lazy('category_list')
    permission_required = 'catalog.add_category'


class CategoryEditView(PermissionRequiredMixin, UpdateView):
    model = Category
    form_class = CategoryForm
    template_name = 'catalog/category_form.html'
    success_url = reverse_lazy('category_list')
    permission_required = 'catalog.change_category'

class CategoryDeleteView(PermissionRequiredMixin, DeleteView):
    model = Category
    template_name = 'catalog/category_confirm_delete.html'
    success_url = reverse_lazy('category_list')
    permission_required = 'catalog.delete_category'

class ProductListView(ListView):
    model = Product
    template_name = 'catalog/product_list.html'
    context_object_name = 'products'

    def get_queryset(self):
        queryset = super().get_queryset()

        category_id = self.request.GET.get('category')
        search = self.request.GET.get('search')
        sorting = self.request.GET.get('sort')

        if category_id:
            try:
                category_id = int(category_id)
            except ValueError:
                return queryset.none()

            queryset = queryset.filter(category__id=category_id)

        if search:
            queryset = queryset.filter(
                Q(name__icontains=search) |
                Q(brand__icontains=search)
            )

        if sorting == 'name_asc':
            queryset = queryset.order_by('name')
        elif sorting == 'name_desc':
            queryset = queryset.order_by('-name')
        elif sorting == 'newest':
            queryset = queryset.order_by('-created_at')
        elif sorting == 'oldest':
            queryset = queryset.order_by('created_at')

        return queryset

class ProductCreateView(OwnerCreateMixin, CreateView):
    model = Product
    form_class = ProductForm
    template_name = 'catalog/product_form.html'
    success_url = reverse_lazy('product_list')
    permission_required = 'catalog.add_product'

class ProductEditView(OwnerRequiredMixin, UpdateView):
    model = Product
    form_class = ProductForm
    template_name = 'catalog/product_edit_form.html'
    success_url = reverse_lazy('product_list')
    permission_required = 'catalog.change_product'

class ProductDeleteView(ProtectedDeleteMixin, OwnerRequiredMixin, DeleteView):
    model = Product
    template_name = 'catalog/product_delete_form.html'
    success_url = reverse_lazy('product_list')
    permission_required = 'catalog.delete_product'

class ProductDetailView(DetailView):
    model = Product
    template_name = 'catalog/product_detail.html'
    context_object_name = 'product'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs);
        context['prices'] = StorePrice.objects.filter(product=self.object).order_by('price')

        return context


