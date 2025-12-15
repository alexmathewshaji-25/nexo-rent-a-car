from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from datetime import datetime

from ..models import Car, RentalRequest
from ..forms import ContactForm, RegisterForm


# ---------------- HOME ----------------
def home(request):
    return render(request, "nexo/home.html")


# ---------------- AUTH ----------------
def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data["password"])
            user.save()
            messages.success(
                request,
                "Registration successful. Please login."
            )
            return redirect("login")
    else:
        form = RegisterForm()

    return render(
        request,
        "nexo/register.html",
        {"form": form}
    )


def login_user(request):
    if request.method == "POST":
        user = authenticate(
            username=request.POST.get("username"),
            password=request.POST.get("password")
        )
        if user is not None:
            login(request, user)
            return redirect("home")

        messages.error(
            request,
            "Invalid username or password."
        )

    return render(request, "nexo/login.html")


def logout_user(request):
    logout(request)
    return redirect("login")


# ---------------- CAR LIST ----------------
def car_list(request):
    cars = Car.objects.all().order_by("-id")
    paginator = Paginator(cars, 5)
    page_number = request.GET.get("page")
    cars_page = paginator.get_page(page_number)

    return render(
        request,
        "nexo/car_list.html",
        {"cars": cars_page}
    )


# ---------------- CONTACT ----------------
def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(
                request,
                "Your message has been sent successfully."
            )
            return redirect("contact")
    else:
        form = ContactForm()

    return render(
        request,
        "nexo/contact.html",
        {"form": form}
    )


# ---------------- REQUEST CAR ----------------
@login_required
def request_car(request, car_id):
    car = get_object_or_404(Car, id=car_id)

    # block booking if car is already active
    active_booking_exists = RentalRequest.objects.filter(
        car=car,
        status__in=["pending", "approved"]
    ).exists()

    if active_booking_exists:
        messages.warning(
            request,
            "This car is currently unavailable."
        )
        return redirect("car_list")

    if request.method == "POST":
        pickup_date = datetime.strptime(
            request.POST["pickup_date"],
            "%Y-%m-%d"
        ).date()

        return_date = datetime.strptime(
            request.POST["return_date"],
            "%Y-%m-%d"
        ).date()

        total_days = (return_date - pickup_date).days + 1

        if total_days <= 0:
            messages.error(
                request,
                "Return date must be after pickup date."
            )
            return redirect(request.path)

        total_amount = total_days * car.price_per_day

        RentalRequest.objects.create(
            user=request.user,
            car=car,
            pickup_date=pickup_date,
            return_date=return_date,
            total_days=total_days,
            total_amount=total_amount,
            status="pending"
        )

        messages.success(
            request,
            "Car rental request submitted successfully."
        )
        return redirect("user_dashboard")

    return render(
        request,
        "nexo/user/request_car.html",
        {"car": car}
    )


# ---------------- USER DASHBOARD ----------------
@login_required
def user_dashboard(request):
    requests = RentalRequest.objects.filter(
        user=request.user
    ).order_by("-created_at")

    return render(
        request,
        "nexo/user/dashboard.html",
        {"requests": requests}
    )
