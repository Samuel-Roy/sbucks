from django.urls import path

from . import views

urlpatterns = [
    path('', views.store, name='store'),
    path('purchases', views.purchases, name='purchases'),
    path('do_purchase/<product_id>', views.do_purchase, name='do_purchase'),
]