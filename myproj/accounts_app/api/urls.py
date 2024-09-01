from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView

from accounts_app.api import views, jwt_auth_view, basic_auth_view

urlpatterns = [
    path('get-jwt-token/', TokenObtainPairView.as_view(), name="get-jwt-token"),
    path('register/', views.UserRegistration.as_view(), name="register-user"),

    # Basic Authorization
    path('my-basic-auth/', basic_auth_view.MyBasicAuthAPI.as_view(), name="my-basic-auth-api"),

    # My JWT Authorization
    path('get-my-jwt-token/', jwt_auth_view.MyJWTGetTokenAPI.as_view(), name='my-jwt-token-obtain'),
    path('auth-my-jwt-token/', jwt_auth_view.MyJWTTokenAuthAPI.as_view(), name="my-jwt-token-auth"),
]
