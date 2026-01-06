
from django.urls import path
from .views import async_users_view

urlpatterns = [
    path("async-users/", async_users_view),
]
