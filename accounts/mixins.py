from django.contrib.auth.mixins import PermissionRequiredMixin
from django.db.models.deletion import ProtectedError

class OwnerCreateMixin(PermissionRequiredMixin):

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)


class OwnerRequiredMixin(PermissionRequiredMixin):

    def get_queryset(self):
        queryset = super().get_queryset()

        if self.request.user.is_superuser:
            return queryset

        return queryset.filter(owner=self.request.user)

class ProtectedDeleteMixin:
    http_method_names = ['get', 'post', 'head', 'options']

    def form_valid(self, form):
        try:
            return super().form_valid(form)

        except ProtectedError:
            form.add_error(
                None,
                'Cannot delete this object because it has associated prices.'
            )

            return self.form_invalid(form)