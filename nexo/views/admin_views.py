from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import user_passes_test
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages

from ..models import Car, RentalRequest
from ..forms import CarForm


# ---------------- ADMIN CHECK ----------------
def is_admin(user):
    return user.is_staff


# ---------------- ADD CAR ----------------
@staff_member_required
def car_add(request):
    form = CarForm(request.POST or None, request.FILES or None)

    if form.is_valid():
        form.save()
        messages.success(
            request,
            "Car added successfully."
        )
        return redirect("car_list")

    return render(
        request,
        "nexo/car_create.html",
        {"form": form}
    )


# ---------------- EDIT CAR ----------------
@staff_member_required
def car_edit(request, id):
    car = get_object_or_404(Car, id=id)
    form = CarForm(
        request.POST or None,
        request.FILES or None,
        instance=car
    )

    if form.is_valid():
        form.save()
        messages.success(
            request,
            "Car details updated successfully."
        )
        return redirect("car_list")

    return render(
        request,
        "nexo/car_edit.html",
        {"form": form}
    )


# ---------------- DELETE CAR ----------------
@staff_member_required
def car_delete(request, id):
    car = get_object_or_404(Car, id=id)
    car.delete()
    messages.success(
        request,
        "Car deleted successfully."
    )
    return redirect("car_list")


# ---------------- ADMIN DASHBOARD ----------------
@user_passes_test(is_admin)
def admin_dashboard(request):
    requests = RentalRequest.objects.all().order_by("-created_at")

    return render(
        request,
        "nexo/admin/dashboard.html",
        {"requests": requests}
    )


# ---------------- APPROVE REQUEST ----------------
@user_passes_test(is_admin)
def approve_request(request, id):
    req = get_object_or_404(RentalRequest, id=id)
    req.status = "approved"
    req.save()

    messages.success(
        request,
        "Rental request approved."
    )
    return redirect("admin_dashboard")


# ---------------- REJECT REQUEST ----------------
@user_passes_test(is_admin)
def reject_request(request, id):
    req = get_object_or_404(RentalRequest, id=id)
    req.status = "rejected"
    req.save()

    messages.warning(
        request,
        "Rental request rejected."
    )
    return redirect("admin_dashboard")


# ---------------- MARK RETURNED ----------------
@user_passes_test(is_admin)
def mark_returned(request, id):
    if request.method == "POST":
        req = get_object_or_404(RentalRequest, id=id)
        req.status = "returned"
        req.save()

        messages.success(
            request,
            "Car marked as returned and is now available."
        )

    return redirect("admin_dashboard")


