from django import template
from datetime import date

register = template.Library()

@register.filter
def days_until_deadline(deadline):
    return (deadline - date.today()).days
