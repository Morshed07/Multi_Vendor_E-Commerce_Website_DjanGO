import copy
from django.views import generic
from django.urls import reverse_lazy
from django.contrib import messages
from django.shortcuts import render, redirect
from django.utils.decorators import method_decorator
from django.views.decorators.cache import never_cache
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.views import (
    PasswordResetView,
    PasswordResetConfirmView
)
from apps.cart.cart import Cart
from .forms import (
    LoginForm,
    UserRegistrationForm,
    ChangePasswordForm,
    SendEmailForm,
    ResetPasswordConfirmForm
)
from .mixins import (
    LogoutRequiredMixin
)
from django.views.generic import TemplateView
from .models import *


@method_decorator(never_cache, name='dispatch')
class Login(LogoutRequiredMixin, generic.View):
    def get(self, *args, **kwargs):
        form = LoginForm()
        context = {
            "form": form
        }
        return render(self.request, 'login.html', context)

    def post(self, *args, **kwargs):
        form = LoginForm(self.request.POST)

        if form.is_valid():
            user = authenticate(
                self.request,
                username=form.cleaned_data.get('username'),
                password=form.cleaned_data.get('password')
            )
            if user:
                login(self.request, user)
                return redirect('home')

            else:
                messages.warning(self.request, "Wrong credentials")
                return redirect('login')

        return render(self.request, 'login.html', {"form": form})


class Logout(generic.View):
    def get(self, *args, **kwargs):
        cart = Cart(self.request)
        current_cart = copy.deepcopy(cart.cart)
        logout(self.request)
        cart.restore_after_logout(current_cart)
        return redirect('login')


@method_decorator(never_cache, name='dispatch')
class Registration(LogoutRequiredMixin, generic.CreateView):
    template_name = 'registration.html'
    form_class = UserRegistrationForm
    success_url = reverse_lazy('login')

    def form_valid(self, form):
        messages.success(self.request, "Registration Successfull !")
        return super().form_valid(form)


@method_decorator(never_cache, name='dispatch')
class ChangePassword(LoginRequiredMixin, generic.FormView):
    template_name = 'change_password.html'
    form_class = ChangePasswordForm
    login_url = reverse_lazy('login')
    success_url = reverse_lazy('login')

    def get_form_kwargs(self):
        context = super().get_form_kwargs()
        context['user'] = self.request.user
        return context

    def form_valid(self, form):
        user = self.request.user
        user.set_password(form.cleaned_data.get('new_password1'))
        user.save()
        messages.success(self.request, "Password changed Successfully !")
        return super().form_valid(form)


class SendEmailToResetPassword(PasswordResetView):
    template_name = 'password_reset.html'
    form_class = SendEmailForm


class ResetPasswordConfirm(PasswordResetConfirmView):
    template_name = 'password_reset_confirm.html'
    form_class = ResetPasswordConfirmForm
    success_url = reverse_lazy('login')

    def form_valid(self, form):
        messages.success(self.request, "Password reset successfully !")
        return super().form_valid(form)
    


# profiles/views.py

def profile_view(request):
    try:
        profile = Profile.objects.get(user=request.user)
    except Profile.DoesNotExist:
        profile = None

    user = request.user  # Accessing the user details directly

    context = {
        "user": user,
        "profile": profile
    }
    return render(request, 'profile.html', context)


        
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
@csrf_exempt

def update_profile(request):
    user = request.user
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        phone = request.POST.get('phone')
        address = request.POST.get('address')
        city = request.POST.get('city')
        state = request.POST.get('state')
        country = request.POST.get('country')
        zip_code = request.POST.get('zip')
        profile_image = request.POST.get('profile_image')

        # Print all the values to the console
        print("First Name:", first_name)
        print("Last Name:", last_name)
        print("Phone:", phone)
        print("Address:", address)
        print("City:", city)
        print("State:", state)
        print("Country:", country)
        print("Zip Code:", zip_code)
        print("Profile Image URL:", profile_image)

        profile, created = Profile.objects.get_or_create(user=request.user)

        profile.first_name = first_name
        profile.last_name = last_name
        profile.mobile_number = phone
        profile.address = address
        profile.city = city
        profile.state = state
        profile.country = country
        profile.Zip_code = zip_code
        profile.image = profile_image  # Assuming you have an image_url field for the profile image

        profile.save()

        return JsonResponse({'status': 'success', 'message': 'Profile updated successfully'})

    return JsonResponse({'status': 'error', 'message': 'Invalid request method'})
