from django.urls import path

from . import views

urlpatterns = [
    path('', views.store, name='store'),
    path('deposit_approvals', views.deposit_approvals, name='deposit_approvals'),
    path('approve_deposit/<int:deposit_id>', views.approve_deposit, name='approve_deposit'),
    path('reject_deposit/<int:deposit_id>', views.reject_deposit, name='reject_deposit'),
    path('deposit', views.deposit, name='deposit'),
    path('do_deposit', views.do_deposit, name='do_deposit'),
    path('purchases', views.purchases, name='purchases'),
    path('do_purchase/<int:product_id>', views.do_purchase, name='do_purchase'),
]