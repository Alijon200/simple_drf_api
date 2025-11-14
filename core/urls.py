from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter



router = DefaultRouter()
router.register('movie', views.MovieModelMOvieSet)



urlpatterns = [
    path("api/", include(router.urls))
]
