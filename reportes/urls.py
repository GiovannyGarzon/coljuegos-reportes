from django.urls import path
from .views import home
from . import views

urlpatterns = [
    path('', home, name='home'),
    path('ventas/', views.ventas, name='ventas'),
    path('pagos/', views.pagos, name='pagos'),
    path('anulaciones/', views.anulaciones, name='anulaciones'),
    path('auditorias/', views.auditoria, name='auditorias'),
    path('establecimientos/', views.establecimientos, name='establecimientos'),
    path('tdv/', views.tdv, name='tdv'),
]