"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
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
from django.views.generic import RedirectView

urlpatterns = [
    path("admin/", admin.site.urls),
    path("funds/", RedirectView.as_view(url="/", permanent=False)),   # old address -> dashboard
    path("projects/", include("projects.urls")),
    path("portfolio/", include("portfolio.urls")),                    # portfolio page
    path("stock/", include("stock.urls")),
    path("mega/", include("mega.urls")),                              # MEGA Park market study (3 pages)                            # Vilnius office stock 3D map
    path("", include("funds.urls")),  
                                                             # dashboard is the home page
]
