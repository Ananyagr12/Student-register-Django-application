from django.urls import path
from . import views

urlpatterns = [
    path('', views.student_list, name='student_list'),
    path('add/', views.add_student, name='add_student'),
    path('update/<int:id>/',views.update_student, name='update_student'),
    path('delete/<int:id>/',views.delete_student, name='delete_student'),
    path('student_register/', views.student_register, name='student_register'),
    path('register/', views.student_register, name='register'),
    path('student_login/', views.student_login, name='student_login'),
    path('login/', views.student_login, name='login'),
    path('logout/', views.student_logout, name='logout'),
]
