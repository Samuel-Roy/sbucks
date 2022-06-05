from django.urls import path

from . import views

urlpatterns = [
    path('', views.store, name='store'),
    path('purchase/<product_id>', views.purchase, name='purchase'),
]