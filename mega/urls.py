from django.urls import path

from . import views

app_name = "mega"

urlpatterns = [
    path("", views.catchments, name="catchments"),
    path("huff/", views.huff, name="huff"),
    path("transport/", views.transport, name="transport"),
]
