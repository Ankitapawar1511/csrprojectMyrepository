from django.contrib import admin

from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):

    list_display = (
        'registration_no',
        'name',
        'email',
        'phone',
        'course',
        'department',
        'year',
        'gender',
    )

    search_fields = (
        'name',
        'registration_no',
        'email',
        'phone',
    )

    list_filter = (
        'gender',
        'course',
        'department',
        'year',
    )

    ordering = (
        'registration_no',
    )