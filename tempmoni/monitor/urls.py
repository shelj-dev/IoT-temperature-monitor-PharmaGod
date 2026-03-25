from django.urls import path
from . import views

urlpatterns = [

    path("api/sensor/", views.receive_sensor),
    path("", views.dashboard),

]