"""legal_matrix URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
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
from legal import views
from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.indexpage,name="indexpage"),
    path('upload_product/',views.upload_product,name="upload_product"),
    path('user_register/',views.user_register,name="user_register"),
    path('user_login/',views.user_login,name="user_login"),
    path('user_register_code/',views.user_register_code,name="user_register_code"),
    path('user_login_validation/',views.user_login_validation,name="user_login_validation"),
    path('user_dashboard/',views.user_dashboard,name="user_dashboard"),
    path('logout_view/',views.logout_view,name="logout_view"),
    path('user_profile/',views.user_profile,name="user_profile"),
    path('user_profile_code/',views.user_profile_code,name="user_profile_code"),
    path("upload_product/",views.upload_product,name="upload_product"),
    path('view_history/',views.view_history,name="view_history"),
    path('admin_login/',views.admin_login,name="admin_login"),
    path('admin_login_validation/',views.admin_login_validation,name="admin_login_validation"),
    path('admin_dashboard/',views.admin_dashboard,name="admin_dashboard"),
    path('view_users/',views.view_users,name="view_users"),
    path('delete_user/<int:id>/',views.delete_user,name="delete_user")
]
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL,document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL,document_root = settings.MEDIA_ROOT)