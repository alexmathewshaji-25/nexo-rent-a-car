from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.contrib import messages
from datetime import datetime

from ..models import Cab, BookingRequest
from ..forms import ContactForm, RegisterForm


def home(request):
    return render(request, "nexo/home.html")


def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            messages.success(request, "Registration successful. Please log in.")
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, "nexo/register.html", {'form': form})


def login_user(request):
    if request.method == "POST":
        user = authenticate(
            username=request.POST['username'],
            password=request.POST['password']
        )
        if user:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, "Invalid username or password.")
    return render(request, "nexo/login.html")


def logout_user(request):
    logout(request)
    return redirect('login')


def cab_list(request):
    cabs = Cab.objects.all().order_by('-id')
    paginator = Paginator(cabs, 5)
    page = request.GET.get('page')
    cabs_page = paginator.get_page(page)
    return render(request, "nexo/cab_list.html", {'cabs': cabs_page})


def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Your message has been sent.")
            return redirect('contact')
    else:
        form = ContactForm()
    return render(request, "nexo/contact.html", {'form': form})

@login_required
def request_cab(request, cab_id):
    cab = get_object_or_404(Cab, id=cab_id)

    # BLOCK duplicate active requests
    has_active_request = BookingRequest.objects.filter(
        user=request.user,
        cab=cab,
        status__in=["pending", "approved"]
    ).exists()

    if has_active_request:
        messages.warning(
            request,
            "You already have an active request for this car."
        )
        return redirect('cab_list')

    if request.method == "POST":
        pickup_date = request.POST['pickup_date']
        return_date = request.POST['return_date']

        pickup = datetime.strptime(pickup_date, "%Y-%m-%d").date()
        drop = datetime.strptime(return_date, "%Y-%m-%d").date()

        total_days = (drop - pickup).days + 1

        if total_days <= 0:
            messages.error(request, "Return date must be after pickup date.")
            return redirect(request.path)

        total_amount = total_days * cab.price_per_km

        BookingRequest.objects.create(
            user=request.user,
            cab=cab,
            pickup_date=pickup,
            return_date=drop,
            total_days=total_days,
            total_amount=total_amount,
            status="pending"
        )

        messages.success(request, "Rental request sent successfully.")
        return redirect('user_dashboard')

    return render(request, "nexo/user/request_cab.html", {"cab": cab})

@login_required
def user_dashboard(request):
    requests = BookingRequest.objects.filter(user=request.user).order_by('-created_at')
    return render(request, "nexo/user/dashboard.html", {
        "requests": requests
    })