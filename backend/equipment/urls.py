from django.urls import path
from . import views

urlpatterns = [
    path('upload/', views.upload_csv, name='upload_csv'),
    path('datasets/', views.get_datasets, name='get_datasets'),
    path('datasets/<int:dataset_id>/', views.get_dataset_detail, name='get_dataset_detail'),
    path('summary/', views.get_summary, name='get_summary'),
]
