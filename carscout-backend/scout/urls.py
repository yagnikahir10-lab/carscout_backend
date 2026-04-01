from django.urls import path
from . import views
from django.contrib.auth.views import LogoutView

urlpatterns = [
    path("seller/",views.ownerDashboardView,name="owner_dashboard"),
    path("buyer/",views.userDashboardView,name="user_dashboard"),
    path('', views.car_list, name='car_list'),
    path('add/', views.car_create, name='car_add'),
    path('car/<int:pk>/', views.car_detail, name='car_detail'),
    path('delete/<int:pk>/', views.car_delete, name='delete_car'),
    path('logout/', views.user_logout, name='logout'),
    path('home/', views.home, name='home'),
    path("send-message/<int:car_id>/",views.send_message,name="send_message"),
    path("load-messages/<int:car_id>/",views.load_messages,name="load_messages"),
    path("my-listings/",views.my_listings,name="my_listings"),
    path("edit-car/<int:pk>/",views.edit_car,name="edit_car"),
    path("cars/", views.car_list, name="car_list"),
    path("compare/",views.compare_cars,name="compare_cars"),
    path("wishlist-toggle/<int:car_id>/",views.toggle_wishlist,name="toggle_wishlist"),
    path("wishlist/",views.wishlist_view,name="wishlist"),
    path("schedule-test-ride/<int:car_id>/",views.schedule_test_ride,name="schedule_test_ride"),
    path("seller/test-rides/",views.seller_test_rides,name="seller_test_rides"),
    path("approve-test-ride/<int:ride_id>/",views.approve_test_ride,name="approve_test_ride"),
    path("reject-test-ride/<int:ride_id>/",views.reject_test_ride,name="reject_test_ride"),
    path("buyer/test-rides/",views.buyer_test_rides,name="buyer_test_rides"),
    path("chat/start/<int:car_id>/", views.start_chat, name="start_chat"),
    path("chat/<int:conversation_id>/", views.chat_page, name="chat_page"),
    path("chat/send/<int:conversation_id>/", views.send_message, name="send_message"),
    path("chat/load/<int:conversation_id>/", views.load_messages, name="load_messages"),
    path("chat/",views.chat_list,name="chat_list"),
]
