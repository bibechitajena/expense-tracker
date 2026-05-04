from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import UserRegistrationForm, UserLoginForm, PreferencesForm


def register_view(request):
    if request.user.is_authenticated:
        return redirect("expenses:dashboard")

    if request.method == "POST":
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(
                request,
                f"Welcome {user.username}! Your account has been created successfully.",
            )
            return redirect("expenses:dashboard")
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = UserRegistrationForm()

    return render(request, "authentication/register.html", {"form": form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect("expenses:dashboard")

    if request.method == "POST":
        form = UserLoginForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get("username")
            password = form.cleaned_data.get("password")
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f"Welcome back, {user.username}!")
                return redirect("expenses:dashboard")
        else:
            messages.error(request, "Invalid username or password.")
    else:
        form = UserLoginForm()

    return render(request, "authentication/login.html", {"form": form})


def logout_view(request):
    logout(request)
    messages.info(request, "You have been logged out successfully.")
    return redirect("authentication:login")


@login_required(login_url="authentication:login")
def preferences_view(request):
    """View for managing user preferences including currency selection"""
    profile = request.user.profile

    if request.method == "POST":
        form = PreferencesForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(
                request, "Your preferences have been updated successfully!"
            )
            return redirect("expenses:dashboard")
    else:
        form = PreferencesForm(instance=profile)

    context = {"form": form, "page_title": "Preferences", "profile": profile}
    return render(request, "authentication/preferences.html", context)
