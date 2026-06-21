from django.urls import path

from .views import (
    HomeView,
    ForgotPasswordDoneView,
    ForgotPasswordView,
    LoginView,
    LogoutView,
    PasswordChangeDoneView,
    PasswordChangeView,
    PasswordResetCompleteView,
    PasswordResetConfirmView,
    ProfileUpdateView,
    ProfileView,
    RegisterView,
)

app_name = 'accounts'

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('profile/', ProfileView.as_view(), name='profile'),
    path('profile/update/', ProfileUpdateView.as_view(), name='profile_update'),
    path('password/change/', PasswordChangeView.as_view(), name='password_change'),
    path('password/change/done/', PasswordChangeDoneView.as_view(), name='password_change_done'),
    path('password/reset/', ForgotPasswordView.as_view(), name='password_reset'),
    path('password/reset/done/', ForgotPasswordDoneView.as_view(), name='password_reset_done'),
    path(
        'password/reset/confirm/<uidb64>/<token>/',
        PasswordResetConfirmView.as_view(),
        name='password_reset_confirm',
    ),
    path(
        'password/reset/complete/',
        PasswordResetCompleteView.as_view(),
        name='password_reset_complete',
    ),
]
