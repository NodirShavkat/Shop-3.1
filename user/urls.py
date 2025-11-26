
from django.urls import path, include
from .views import login_page, logout_page, register_view

app_name = 'user'

urlpatterns = [
    path('login/', login_page, name='login_page'),
    path('logout/', logout_page, name='logout_page'),
    path("register/", register_view, name="register"),
]


'''
http://127.0.0.1:8000/user/login

'''