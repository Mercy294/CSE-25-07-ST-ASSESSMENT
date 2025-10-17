from django.shortcuts import render
from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect

# Create your views here.
def loginPage(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect("home")  # change to your desired page
        else:
            messages.error(request, "Invalid email/phone number or password.")
    return render(request, "index.html")

def signupPage(request):
    errors = {}
    if request.method == "POST":
        full_name = request.POST.get("full_name", "").strip()
        email = request.POST.get("email", "").strip()
        phone_number = request.POST.get("phone_number", "").strip()
        password = request.POST.get("password", "").strip()
        confirm_password = request.POST.get("confirm_password", "").strip()

        # Validate empty fields
        if not full_name:
            errors["full_name"] = "Full Name is required."
        if not email:
            errors["email"] = "Email is required."
        if not phone_number:
            errors["phone_number"] = "Phone Number is required."
        if not password:
            errors["password"] = "Password is required."
        if not confirm_password:
            errors["confirm_password"] = "Confirm Password is required."
        elif password != confirm_password:
            errors["confirm_password"] = "Passwords do not match."

        if not errors:
            # Here you would typically save to a database or authenticate
            messages.success(request, f"Signup successful for {full_name}!")
            return redirect("signup")  # Redirect to the same page or a success page
        else:
            for field, error in errors.items():
                messages.error(request, error)

    return render(request, "signup.html", {"errors": errors})
