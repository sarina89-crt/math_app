from django import template

register = template.Library()

@register.filter(name="my_filter")
def my_filter(value):
    return value