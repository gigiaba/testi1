from django.urls import path
from . import views

urlpatterns = [
    path('all', views.all_users, name='all_users'),
    path('<int:id>', views.user_by_id, name='user_by_id'),
    path('gmail', views.gmail_users, name='gmail_users'),
]
