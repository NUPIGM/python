from django.urls import path
from . import views

urlpatterns = [
  path('',views.Index.as_view()),
  path('video/',views.Video.as_view()),
]