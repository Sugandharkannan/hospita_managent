from django.urls import path
from . import views

app_name = 'wards'

urlpatterns = [
    # Ward URLs
    path('', views.ward_list, name='ward_list'),
    path('create/', views.ward_create, name='ward_create'),
    path('<int:pk>/', views.ward_detail, name='ward_detail'),
    path('<int:pk>/update/', views.ward_update, name='ward_update'),  # changed from ward_edit
    path('<int:pk>/delete/', views.ward_delete, name='ward_delete'),

    # Bed URLs
    path('beds/', views.bed_list, name='bed_list'),
    path('beds/create/', views.bed_create, name='bed_create'),
    path('beds/<int:pk>/update/', views.bed_update, name='bed_update'),  # changed from bed_edit
    path('beds/<int:pk>/delete/', views.bed_delete, name='bed_delete'),
]
