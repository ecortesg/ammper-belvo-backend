from django.urls import path
from .views import (
    UserRegister,
    UserLogin,
    InstitutionListView,
    InstitutionDetailView,
    LinkListView,
    AccountListView,
    AccountDetailView,
    TransactionListView,
)
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    path("auth/register/", UserRegister.as_view(), name="register"),
    path("auth/login/", UserLogin.as_view(), name="login"),
    path("institutions/", InstitutionListView.as_view(), name="institutions"),
    path("institutions/<str:institution_id>/", InstitutionDetailView.as_view(), name="institution-detail"),
    path("links/", LinkListView.as_view(), name="links"),
    path("accounts/", AccountListView.as_view(), name="accounts"),
    path("accounts/<str:account_id>/", AccountDetailView.as_view(), name="account-detail"),
    path("transactions/", TransactionListView.as_view(),
         name="transactions"),
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]
