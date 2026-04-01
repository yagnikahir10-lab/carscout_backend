from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login
from .forms import UserSignupForm,UserLoginForm
from django.core.mail import send_mail
from django.conf import settings

# Create your views here.
import random

from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.conf import settings
from django.contrib.auth import get_user_model

User = get_user_model()

from .forms import UserSignupForm
from .models import Profile


def userSignupView(request):

    if request.method == "POST":

        form = UserSignupForm(request.POST)

        if form.is_valid():

            email = form.cleaned_data['email']

            user = form.save(commit=False)

            user.is_active = False   # deactivate until OTP verified

            user.save()


            otp = str(random.randint(100000, 999999))


            Profile.objects.create(

                user=user,
                email_otp=otp

            )


            send_mail(

                subject="Your Email Verification OTP",

                message=f"Your OTP is {otp}",

                from_email=settings.EMAIL_HOST_USER,

                recipient_list=[email]

            )


            request.session['user_id'] = user.id


            return redirect('verify_email_otp')


        return render(
            request,
            'core/signup.html',
            {'form': form}
        )


    form = UserSignupForm()

    return render(
        request,
        'core/signup.html',
        {'form': form}
    )

    

from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login

def userLoginView(request):

    if request.method == "POST":
        form = UserLoginForm(request.POST)

        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']

            user = authenticate(request, email=email, password=password)

            print(user)   # DEBUG
            if user:
                login(request, user)
                print(user.role)  # DEBUG

                if user.role == "seller":
                    return redirect("owner_dashboard")

                elif user.role == "buyer":
                    return redirect("user_dashboard")

                else:
                    return redirect("car_list")  # fallback

        return render(request, "core/login.html", {"form": form})

    form = UserLoginForm()
    return render(request, "core/login.html", {"form": form})

from django.contrib.auth import login


from django.contrib.auth import get_user_model
from django.shortcuts import render, redirect
from .models import Profile

User = get_user_model()


def verify_email_otp(request):

    if request.method == "POST":

        entered_otp = request.POST.get("otp")

        user_id = request.session.get("user_id")

        if not user_id:
            return redirect("signup")

        user = User.objects.get(id=user_id)

        profile = Profile.objects.get(user=user)


        if profile.email_otp == entered_otp:

            profile.otp_verified = True
            profile.save()

            user.is_active = True
            user.save()

            return redirect("login")

    return render(request, "core/verify_email_otp.html")

import random
from django.http import JsonResponse
from django.core.mail import send_mail
from django.conf import settings
from django.contrib.auth import get_user_model
from .models import Profile

User = get_user_model()


def resend_email_otp(request):

    user_id = request.session.get("user_id")

    if not user_id:
        return JsonResponse({"status": "error"})


    user = User.objects.get(id=user_id)

    profile = Profile.objects.get(user=user)


    otp = str(random.randint(100000, 999999))

    profile.email_otp = otp
    profile.save()


    send_mail(

        subject="Your new OTP code",

        message=f"Your new OTP is {otp}",

        from_email=settings.EMAIL_HOST_USER,

        recipient_list=[user.email]

    )


    return JsonResponse({"status": "sent"})

import random

from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.conf import settings
from django.contrib.auth import get_user_model

from .models import Profile
from .forms import ForgotPasswordForm

User = get_user_model()


def forgot_password_view(request):

    if request.method == "POST":

        form = ForgotPasswordForm(request.POST)

        if form.is_valid():

            email = form.cleaned_data["email"]

            try:

                user = User.objects.get(email=email)

            except User.DoesNotExist:

                return render(
                    request,
                    "core/forgot_password.html",
                    {
                        "form": form,
                        "error": "Email not found"
                    }
                )


            otp = str(random.randint(100000, 999999))

            profile = Profile.objects.get(user=user)

            profile.email_otp = otp
            profile.save()


            send_mail(

                subject="Password Reset OTP",

                message=f"Your password reset OTP is {otp}",

                from_email=settings.EMAIL_HOST_USER,

                recipient_list=[email]

            )


            request.session["reset_user_id"] = user.id


            return redirect("verify_reset_otp")


    else:

        form = ForgotPasswordForm()


    return render(
        request,
        "core/forgot_password.html",
        {"form": form}
    )

def verify_reset_otp(request):

    if request.method == "POST":

        entered_otp = request.POST.get("otp")

        user_id = request.session.get("reset_user_id")

        if not user_id:

            return redirect("forgot_password")


        user = User.objects.get(id=user_id)

        profile = Profile.objects.get(user=user)


        if profile.email_otp == entered_otp:

            request.session["otp_verified"] = True

            return redirect("reset_password")


    return render(request, "core/verify_reset_otp.html")

from .forms import ResetPasswordForm


def reset_password_view(request):

    if not request.session.get("otp_verified"):

        return redirect("forgot_password")


    if request.method == "POST":

        form = ResetPasswordForm(request.POST)

        if form.is_valid():

            password1 = form.cleaned_data["password1"]
            password2 = form.cleaned_data["password2"]


            if password1 != password2:

                return render(
                    request,
                    "core/reset_password.html",
                    {
                        "form": form,
                        "error": "Passwords do not match"
                    }
                )


            user_id = request.session.get("reset_user_id")

            user = User.objects.get(id=user_id)

            user.set_password(password1)

            user.save()


            del request.session["reset_user_id"]
            del request.session["otp_verified"]


            return redirect("login")


    else:

        form = ResetPasswordForm()


    return render(
        request,
        "core/reset_password.html",
        {"form": form}
    )


