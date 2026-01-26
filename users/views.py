import random

from django.shortcuts import render, redirect
from django.views import View
from cities_light.models import Country
from django.contrib.auth import login, authenticate, logout
from eskiz_sms import EskizSMS

from .models import *

eskiz = EskizSMS(email="Turdaliyevhasanali60@gmail.com", password="WDsPeYIFdbwXNJm4nLxUdDpGLLDDmzRSyLVEfUyo")


class RegisterView(View):
    def get(self, request):
        countries = Country.objects.all()
        context = {
            'countries': countries
        }
        return render(request, 'register.html', context)

    def post(self, request):
        if request.POST.get('password') == request.POST.get('confirm_password'):
            if request.POST.get('username') not in User.objects.values_list('username', flat=True):
                code = random.randint(100000, 999999)

                user = User.objects.create_user(
                    username=request.POST.get('phone_number'),
                    password=request.POST.get('password'),
                    first_name=request.POST.get('first_name'),
                    last_name=request.POST.get('last_name'),
                    gender=request.POST.get('gender'),
                    country=Country.objects.get(id=request.POST.get('country_id')),
                    city=request.POST.get('city'),
                    confirmation_code=code,
                    phone_number=request.POST.get('phone_number'),
                )
                login(request, user)
                eskiz.send_sms(user.phone_number, "Bu Eskiz dan test", from_whom='4546', callback_url=None)
                print(code)
                return redirect('register-confirm')
        return self.get(request)


class RegisterConfirmView(View):
    def get(self, request):
        if request.user.is_authenticated:
            return render(request, 'register-confirm.html')
        return redirect('register')

    def post(self, request):
        if request.user.is_authenticated:
            user = request.user

            if user.confirmation_code == request.POST.get('confirmation_code'):
                user.confirmed = True
                user.save()
                return redirect('login')
            else:
                return self.get(request)
        return redirect('register')


class LoginView(View):
    def get(self, request):
        return render(request, 'login.html')

    def post(self, request):
        user = authenticate(
            username=request.POST.get('username'),
            password=request.POST.get('password')
        )

        if user is not None:
            login(request, user)
            return redirect('home')
        return self.get(request)


def logout_view(request):
    logout(request)
    return redirect('home')
