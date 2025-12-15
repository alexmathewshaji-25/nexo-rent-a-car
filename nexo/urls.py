from django.urls import path
from nexo.views import user_views, admin_views

urlpatterns = [

    # ---------------- HOME ----------------
    path("", user_views.home, name="home"),

    # ---------------- AUTH ----------------
    path("login/", user_views.login_user, name="login"),
    path("logout/", user_views.logout_user, name="logout"),
    path("register/", user_views.register, name="register"),

    # ---------------- USER ----------------
    path("dashboard/", user_views.user_dashboard, name="user_dashboard"),
    path("cars/", user_views.car_list, name="car_list"),
    path("cars/request/<int:car_id>/", user_views.request_car, name="request_car"),
    path("contact/", user_views.contact, name="contact"),

    # ---------------- CAR MANAGEMENT (ADMIN) ----------------
    path("cars/add/", admin_views.car_add, name="car_add"),
    path("cars/edit/<int:id>/", admin_views.car_edit, name="car_edit"),
    path("cars/delete/<int:id>/", admin_views.car_delete, name="car_delete"),

    # ---------------- ADMIN DASHBOARD ----------------
    path("admin-dashboard/", admin_views.admin_dashboard, name="admin_dashboard"),

    # ---------------- RENTAL ACTIONS ----------------
    path(
        "manage/requests/approve/<int:id>/",
        admin_views.approve_request,
        name="approve_request"
    ),
    path(
        "manage/requests/reject/<int:id>/",
        admin_views.reject_request,
        name="reject_request"
    ),
    path(
        "manage/requests/return/<int:id>/",
        admin_views.mark_returned,
        name="mark_returned"
    ),
]
