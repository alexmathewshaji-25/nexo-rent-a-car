from django.urls import path
from nexo.views import user_views, admin_views

urlpatterns = [
    path('', user_views.home, name='home'),

    # user
    path('dashboard/', user_views.user_dashboard, name='user_dashboard'),
    path('cabs/', user_views.cab_list, name='cab_list'),
    path('cabs/request/<int:cab_id>/', user_views.request_cab, name='request_cab'),

    # auth
    path('login/', user_views.login_user, name='login'),
    path('logout/', user_views.logout_user, name='logout'),
    path('register/', user_views.register, name='register'),


    path('cabs/', user_views.cab_list, name='cab_list'),
    path('contact/', user_views.contact, name='contact'),

    path('cabs/add/', admin_views.cab_add, name='cab_add'),
    path('cabs/edit/<int:id>/', admin_views.cab_edit, name='cab_edit'),
    path('cabs/delete/<int:id>/', admin_views.cab_delete, name='cab_delete'),

    # custom admin (NOT Django admin)
    path("admin-dashboard/", admin_views.admin_dashboard, name="admin_dashboard"),

    path("manage/requests/approve/<int:id>/", admin_views.approve_request, name="approve_request"),
    path("manage/requests/reject/<int:id>/", admin_views.reject_request, name="reject_request"),


]


    
