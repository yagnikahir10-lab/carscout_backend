from django.contrib import admin
from django.urls import path
from . import views
from django.contrib.auth.views import LogoutView

urlpatterns = [
    path('signup/',views.userSignupView,name='signup'),
    path('login/', views.userLoginView, name='login'),
    path('logout/', LogoutView.as_view(next_page='home'), name='logout'),
    path("verify-email-otp/",views.verify_email_otp,name="verify_email_otp"),
    path("resend-email-otp/",views.resend_email_otp,name="resend_email_otp"),
    path("forgot-password/",views.forgot_password_view,name="forgot_password"),
    path("verify-reset-otp/",views.verify_reset_otp,name="verify_reset_otp"),
    path("reset-password/",views.reset_password_view,name="reset_password"),
]