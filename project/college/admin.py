from django.contrib import admin
from .models import student, aboutus , contactus

# Register your models here.
@admin.register(student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'age', 'email', 'dept')
    search_fields = ('name', 'email', 'dept')
    list_filter = ('dept', 'age')

@admin.register(aboutus)
class AboutUsAdmin(admin.ModelAdmin):
    list_display = ('college_name', 'location', 'established_year')


@admin.register(contactus)
class ContactUsAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'message')
    search_fields = ('name', 'email')
