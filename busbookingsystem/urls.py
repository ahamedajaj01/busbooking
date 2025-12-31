from django.urls import path
from . import views

urlpatterns = [
    path("search-buses/",views.BusSearchView.as_view(),name="search-buses"),
    path("bus-booking/",views.BookingView.as_view(),name="book-bus"),
]