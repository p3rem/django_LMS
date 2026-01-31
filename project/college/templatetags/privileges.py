from django import template

register = template.Library()

@register.filter(name='has_privilege')
def has_privilege(admin_obj, name):
    try:
        if not admin_obj:
            return False
        return bool(admin_obj.has_privilege(name))
    except Exception:
        return False
