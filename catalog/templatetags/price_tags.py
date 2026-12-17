from django import template

register = template.Library()


@register.filter
def price_eur(value):
    if value is None or value == '':
        return '—'

    return f'{value:.2f} €'


@register.simple_tag
def alert_status(is_triggered):
    if is_triggered:
        return 'Target price reached!'

    return 'Waiting for price drop'