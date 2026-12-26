from django.urls import path
from rest_framework_simplejwt.views import (
    TokenRefreshView,
    TokenVerifyView
)

from ..views import (
    RegistrationApi,
    CustomObtain_auth_token,
    CustomTokenDestroy,
    CustomTokenObtainPairView,
    ChangePasswordApiViews
)

urlpatterns = [
    # registrations
    path('registrations/', RegistrationApi.as_view(), name='registrations'),

    # change password
    path('change-password/', ChangePasswordApiViews.as_view(), name='change_password'),
    # reset password

    # login token
    path('token/login/', CustomObtain_auth_token.as_view(), name='token_login'),
    # logout token
    path('token/logout/', CustomTokenDestroy.as_view(), name='token_login'),

    # login jwt
    path('jwt/create/', CustomTokenObtainPairView.as_view(), name='jwt_access'),
    path('jwt/refresh/', TokenRefreshView.as_view(), name='jwt_refresh'),
    path('jwt/verify/', TokenVerifyView.as_view(), name='jwt_verify'),
]
