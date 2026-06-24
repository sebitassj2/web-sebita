from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.index, name='index'),
    path('menu/', views.menu, name='menu'),
    path('nosotros/', views.nosotros, name='nosotros'),
    path('carrito/', views.carrito, name='carrito'),
    path('confirmacion/', views.confirmacion, name='confirmacion'),
    
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('registro/', views.registro, name='registro'),
    
    path('procesar-pedido/', views.procesar_pedido, name='procesar_pedido'),
    path('pagar/<int:pedido_id>/', views.simular_pago, name='simular_pago'),
    
    path('perfil/', views.perfil, name='perfil'),
    path('mis-pedidos/', views.mis_pedidos, name='mis_pedidos'),
    
    path('panel-admin/', views.panel_admin, name='panel_admin'),
    path('cambiar-estado/<int:pedido_id>/', views.cambiar_estado_pedido, name='cambiar_estado_pedido'),
    
    path('producto/nuevo/', views.producto_nuevo, name='producto_nuevo'),
    path('producto/editar/<int:producto_id>/', views.producto_editar, name='producto_editar'),
    path('producto/eliminar/<int:producto_id>/', views.producto_eliminar, name='producto_eliminar'),

    path('password_reset/', auth_views.PasswordResetView.as_view(template_name='appcanela/password_reset.html'), name='password_reset'),
    path('password_reset/done/', auth_views.PasswordResetDoneView.as_view(template_name='appcanela/password_reset_done.html'), name='password_reset_done'),
    path('reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(template_name='appcanela/password_reset_confirm.html'), name='password_reset_confirm'),
    path('reset/done/', auth_views.PasswordResetCompleteView.as_view(template_name='appcanela/password_reset_complete.html'), name='password_reset_complete'),
]