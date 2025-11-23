"""
URL configuration for autopecas_system project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from core import views as core_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('autopecas_system.api_urls')),
    path('api-auth/', include('rest_framework.urls')),
    path('', core_views.dashboard, name='dashboard'),
    path('pdv/', core_views.pdv, name='pdv'),
    path('relatorios/', core_views.relatorios, name='relatorios'),
    path('fornecedores/', core_views.lista_fornecedores, name='lista_fornecedores'),
    path('fornecedor/<int:fornecedor_id>/', core_views.detalhe_fornecedor, name='detalhe_fornecedor'),
    path('comparador/', core_views.comparador_precos, name='comparador_precos'),
    path('cotacao/nova/', core_views.cadastrar_cotacao, name='cadastrar_cotacao'),
    path('relatorio/fornecedores/', core_views.relatorio_melhores_fornecedores, name='relatorio_fornecedores'),
    path('api/produto/buscar/', core_views.api_buscar_produto, name='api_buscar_produto'),
    path('api/produto/<int:produto_id>/cotacoes/', core_views.api_cotacoes_produto, name='api_cotacoes_produto'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
