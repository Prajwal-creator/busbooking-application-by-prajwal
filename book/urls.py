from django.urls import path
from . import views

urlpatterns = [
    path('home/', views.home, name='home'),
    path('seats/<int:id>', views.seat, name='seat'),
    path("bus/<int:bus_id>/book/", views.seat, name="book_seats"),
    path("booking/", views.booking_page, name="booking_form"),
    path("verify-otp/<int:buss_id>/", views.verify_otp, name="verify_otp"),
    path("booking-success/<int:booking_id>/", views.booking_success, name="booking_success"),
    path('',views.loginn,name="login"),
    path('signup/',views.signup,name="signup"),
    path("logout/", views.user_logout, name="logout"),
    path("bookings",views.details_book, name="details_book"),
    path('adminn/',views.adm,name="adminn"),
    path('review/<int:id_bus>',views.rev,name="review"),
    path('reviews/<int:id_bus>',views.review_display,name="revie"),
]