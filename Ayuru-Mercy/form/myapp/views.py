from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.contrib import messages


def signupPage(request):
    errors = {}
    form_data = {
        "full_name": "",
        "email": "",
        "password": "",
        "confirm_password": "",
        "phone_number": "",
    }

    if request.method == "POST":
        form_data["full_name"] = request.POST.get("full_name", "").strip()
        form_data["email"] = request.POST.get("email", "").strip()
        form_data["password"] = request.POST.get("password", "").strip()
        form_data["confirm_password"] = request.POST.get("confirm_password", "").strip()
        form_data["phone_number"] = request.POST.get("phone_number", "").strip()

        # Validation
        if not form_data["full_name"]:
            errors["full_name"] = True
        if not form_data["email"]:
            errors["email"] = True
        if not form_data["password"] or len(form_data["password"]) < 6:
            errors["password"] = True
        if form_data["password"] != form_data["confirm_password"]:
            errors["confirm_password"] = True
        if not form_data["phone_number"]:
            errors["phone_number"] = True

        if not errors:
            if User.objects.filter(username=form_data["email"]).exists():
                errors["email"] = True
            else:
                # For phone number, you need a profile or custom user model
                User.objects.create_user(
                    username=form_data["email"],
                    email=form_data["email"],
                    password=form_data["password"],
                    first_name=form_data["full_name"],
                )
                return redirect("loginPage")

    return render(request, "signup.html", {"errors": errors, "form_data": form_data})


def loginPage(request):
    errors = {}
    form_data = {"username": "", "password": ""}

    if request.method == "POST":
        form_data["username"] = request.POST.get("username", "").strip()
        form_data["password"] = request.POST.get("password", "").strip()

        if not form_data["username"]:
            errors["username"] = True
        if not form_data["password"]:
            errors["password"] = True

        if not errors:
            user = authenticate(
                request,
                username=form_data["username"],
                password=form_data["password"],
            )
            if user is not None:
                login(request, user)
                return redirect("success")
            else:
                errors["username"] = True
                errors["password"] = True
            # Add this line
            messages.success(request, "Account created successfully! – Login")
            return redirect("signupPage")

    return render(request, "index.html", {"errors": errors, "form_data": form_data})


# success page
def success(request):
    return render(request, "success.html")
