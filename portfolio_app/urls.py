from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
# path must be defined in views
path('students/', views.StudentListView.as_view(), name='student-list'),

path('students/<int:pk>/', views.StudentDetailView.as_view(), name='student-detail'),

path('portfolio/<int:pk>/', views.PortfolioDetailView.as_view(), name='portfolio-detail'),

path('portfolio/create/', views.PortfolioCreateView.as_view(), name='portfolio-create'),

path('students/create/', views.StudentCreateView.as_view(), name='student-create'),

]




