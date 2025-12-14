from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.decorators import user_passes_test
from ..models import BookingRequest

from ..models import Cab
from ..forms import CabForm


@staff_member_required
def cab_add(request):
    if request.method == "POST":
        form = CabForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("cab_list")
    else:
        form = CabForm()
    return render(request, "nexo/cab_create.html", {"form": form})


@staff_member_required
def cab_edit(request, id):
    cab = get_object_or_404(Cab, id=id)
    if request.method == "POST":
        form = CabForm(request.POST, request.FILES, instance=cab)
        if form.is_valid():
            form.save()
            return redirect("cab_list")
    else:
        form = CabForm(instance=cab)
    return render(request, "nexo/cab_edit.html", {"form": form})


@staff_member_required
def cab_delete(request, id):
    cab = get_object_or_404(Cab, id=id)
    cab.delete()
    return redirect("cab_list")



# only admin/superuser allowed
def is_admin(user):
    return user.is_staff

@user_passes_test(is_admin)
def admin_dashboard(request):
    requests = BookingRequest.objects.all().order_by('-created_at')
    return render(request, "nexo/admin/dashboard.html", {
        "requests": requests
    })

@user_passes_test(is_admin)
def approve_request(request, id):
    req = get_object_or_404(BookingRequest, id=id)
    req.status = "approved"
    req.save()
    return redirect("admin_dashboard")


@user_passes_test(is_admin)
def reject_request(request, id):
    req = get_object_or_404(BookingRequest, id=id)
    req.status = "rejected"
    req.save()
    return redirect("admin_dashboard")
