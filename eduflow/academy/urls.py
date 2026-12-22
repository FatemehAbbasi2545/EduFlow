from django.urls import path

from . import views

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('courses/', views.course_list, name='course_list'),
    path('courses/<int:course_id>/', views.course_detail, name='course_detail'),
]

# urlpatterns = [
#     path('', views.HomeView.as_view(), name='home'),
#     path('courses/', views.CourseListView.as_view(), name='course_list'),
#     path('courses/<int:course_id>/', views.CourseDetailView.as_view(), name='course_detail'),
# ]

