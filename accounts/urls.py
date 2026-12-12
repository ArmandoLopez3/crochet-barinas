from django.urls import path
from .views import LoginAPIView, LogoutAPIView, PerfilAPIView, RegistroAPIView

urlpatterns = [
    path("registro/", RegistroAPIView.as_view(), name="cuentas-registro"),
    path("login/", LoginAPIView.as_view(), name="cuentas-login"),
    path("perfil/", PerfilAPIView.as_view(), name="cuentas-perfil"),
    path("logout/", LogoutAPIView.as_view(), name="cuentas-logout"),
]