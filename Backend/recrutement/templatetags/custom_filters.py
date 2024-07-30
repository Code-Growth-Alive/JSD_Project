from django import template
from datetime import date
import os

register = template.Library()

@register.filter
def days_until_deadline(deadline):
    return (deadline - date.today()).days

@register.filter
def file_name(value):
    return os.path.basename(value)