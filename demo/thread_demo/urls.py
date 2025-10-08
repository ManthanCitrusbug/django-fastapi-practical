from django.urls import path
from . import views

urlpatterns = [
    path('thread-info/', views.ThreadInfoView.as_view(), name='thread-info'),
    path('another-thread-info/', views.AnotherThreadInfoView.as_view(), name='another-thread-info'),
]
