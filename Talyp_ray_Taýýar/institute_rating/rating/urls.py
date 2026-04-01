from django.urls import path
from . import views

urlpatterns = [
    path('', views.rating_list, name='rating_list'),
    path('get-student-details/<int:student_id>/', views.get_student_details, name='get_student_details'),
]