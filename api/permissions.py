from rest_framework.permissions import BasePermission


class CanViewPriceAlerts(BasePermission):

    def has_permission(self, request, view):
        return request.user.has_perm(
            'alerts.view_pricealert'
        )
