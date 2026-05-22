from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.home_view, name='home'),
    path('predict/', views.predict_view, name='predict'),
    path('compare/', views.compare_view, name='compare'),
    path('analytics/', views.analytics_view, name='analytics'),
    path('about/', views.about_view, name='about'),
    path('api/districts/<int:region_id>/', views.get_districts, name='get_districts'),
]
