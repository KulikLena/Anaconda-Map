from django.urls import path

from . import views

app_name = "stock"

urlpatterns = [
    path("", views.stock_map, name="map"),
    path("route/", views.route_map, name="route"),
    path ("z135_be_nuomininku/",views.z135_page1,name="z135_be_nuomininku"),
    path ("z135_su_nuomininkais/",views.z135_page2,name="z135_su_nuomininkais")

]
