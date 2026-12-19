from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('books/', views.browse_books, name='browse_books'),
    path('add-book/', views.add_book, name='add_book'),
    path('my-books/', views.my_books, name='my_books'),path('request-book/<int:book_id>/', views.request_book, name='request_book'),
    path('my-requests/', views.my_requests, name='my_requests'),
    path('received-requests/', views.received_requests, name='received_requests'),
    path(
    'update-request/<int:request_id>/',
    views.update_request_status,
    name='update_request_status'
), 
path('edit-book/<int:book_id>/', views.edit_book, name='edit_book'), 
path('delete-book/<int:book_id>/', views.delete_book, name='delete_book'),
path('profile/', views.profile, name='profile'),
path(
    'cancel-request/<int:request_id>/',
    views.cancel_book_request,
    name='cancel_book_request'
),
path('book/<int:book_id>/', views.book_details, name='book_details'),
]
