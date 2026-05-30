from django.contrib import admin
from .models import Subject, ClassSession


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display  = ('code', 'name')
    search_fields = ('code', 'name')


@admin.register(ClassSession)
class ClassSessionAdmin(admin.ModelAdmin):
    list_display   = ('subject', 'date', 'start_time', 'end_time', 'teacher', 'room')
    list_filter    = ('date', 'subject')
    search_fields  = ('subject__name', 'teacher')
    ordering       = ('date', 'start_time')
    date_hierarchy = 'date'
