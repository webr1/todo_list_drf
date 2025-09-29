from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import APIViewsToDoList,index


urlpatterns = [
    path("", index, name="index"),                
    path("list/",APIViewsToDoList.as_view()),
    path("list/<int:pk>/",APIViewsToDoList.as_view()),

]
from django.urls import path
from django.views.decorators.csrf import csrf_exempt
from .views import APIViewsToDoList, index

urlpatterns = [
    path("", index, name="index"),
    path("list/", csrf_exempt(APIViewsToDoList.as_view())),
    path("list/<int:pk>/", csrf_exempt(APIViewsToDoList.as_view())),
]
