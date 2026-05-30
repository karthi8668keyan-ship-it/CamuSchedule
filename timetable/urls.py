from django.urls import path
from . import views

app_name = 'timetable'

urlpatterns = [
    path('',          views.timetable_view, name='home'),
    path('api/schedule/', views.schedule_api,   name='api_schedule'),
]
