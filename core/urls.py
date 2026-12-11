
from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('documents/', views.document_vault, name='document_vault'),
    path('medicines/', views.medicines_allergies, name='medicines_allergies'),
    path('post-visit/', views.post_visit_tracker, name='post_visit_tracker'),
    path('symptoms/', views.symptom_timeline, name='symptom_timeline'),
    path('visit-preparation/', views.visit_preparation, name='visit_preparation'),
    path('health/', views.health_check, name='health_check'),
]
