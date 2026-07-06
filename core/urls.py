from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from servicos.views import ServicoViewSet
from agendamentos.views import AgendamentoViewSet

router = DefaultRouter()
router.register(r'servicos', ServicoViewSet)
router.register(r'agendamentos', AgendamentoViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]