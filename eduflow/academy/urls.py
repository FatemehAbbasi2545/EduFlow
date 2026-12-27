from django.urls import path

from . import views

urlpatterns = [
    path('courses/create/', views.CourseCreateView.as_view(), name='course_create'),
    path('courses/<int:course_id>/lessons/create/', views.LessonCreateView.as_view(), name='lesson_create'),
    path('', views.HomeView.as_view(), name='home'),
    path('courses/', views.CourseListView.as_view(), name='course_list'),
    path('courses/<int:course_id>/', views.CourseDetailView.as_view(), name='course_detail'),
]

