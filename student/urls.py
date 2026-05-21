from django.urls import path

from student.views import RegisterStudentView, StudentListView, StudentUpdateView, StudentDeleteView

urlpatterns = [
    path('', RegisterStudentView.as_view(), name='register'),
    path('students/', StudentListView.as_view(), name='student_list'),
    path('update/<int:pk>/', StudentUpdateView.as_view(), name='student_update'),
    path('delete/<int:pk>/', StudentDeleteView.as_view(), name='student_delete'),
]