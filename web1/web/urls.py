"""
URL configuration for web project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from app01 import views

urlpatterns = [
    path('',views.user_list),
    path('admin/', admin.site.urls),
    path('depart/list', views.depart_list),
    path('depart/add', views.depart_add),
    path('depart/delete', views.depart_delete),
    path('depart/<int:nid>/edit', views.depart_edit),

    path('user/list', views.user_list),
    path('user/add', views.user_add),
    path('user/delete', views.user_delete),
    path('user/<int:nid>/edit', views.user_edit),

    path('pretty/list', views.pretty_list),
    path('pretty/add',views.pretty_add),

    path('admin/list',views.admin_list),
    path('admin/add',views.admin_add),
    path('admin/<int:nid>/edit',views.admin_edit),
    path('admin/<int:nid>/reset',views.admin_reset),

    path('login',views.login),
    path('login/img',views.login_img),
    path('logout',views.logout),

    path('oder/list',views.oder_list),
    path('oder/add',views.oder_add),
    path('oder/<int:nid>/edit',views.oder_edit),


]
