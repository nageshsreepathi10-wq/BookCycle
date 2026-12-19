from .models import Book
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from .forms import BookForm
from django.shortcuts import render, redirect, get_object_or_404
from .models import Book, BookRequest
from .forms import BookRequestForm
from django.db.models import Q
from django.core.paginator import Paginator
from django.contrib import messages




@login_required
def browse_books(request):
    query = request.GET.get('q', '')
    transaction_type = request.GET.get('type', '')
    sort_by = request.GET.get('sort', 'latest')

    # Get available books
    books = Book.objects.filter(status='available')

    # Search books
    if query:
        books = books.filter(
            Q(title__icontains=query) |
            Q(author__icontains=query) |
            Q(subject__icontains=query)
        )

    # Filter by transaction type
    if transaction_type in ['exchange', 'borrow', 'free']:
        books = books.filter(transaction_type=transaction_type)

    # Sort books
    if sort_by == 'oldest':
        books = books.order_by('created_at')
    elif sort_by == 'title':
        books = books.order_by('title')
    else:
        sort_by = 'latest'
        books = books.order_by('-created_at')

    # Pagination
    paginator = Paginator(books, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'books/browse_books.html', {
        'books': page_obj,
        'page_obj': page_obj,
        'query': query,
        'selected_type': transaction_type,
        'selected_sort': sort_by,
    })


def register(request):

    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')

    else:
        form = UserCreationForm()

    return render(request, 'books/register.html', {'form': form})
def home(request):
    return render(request, 'books/home.html')
@login_required
def dashboard(request):
    available_books = Book.objects.filter(
        status='available'
    ).order_by('-created_at')

    return render(request, 'books/dashboard.html', {
        'available_books': available_books
    })
@login_required
def add_book(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            book = form.save(commit=False)
            book.owner = request.user
            book.save()
            return redirect('browse_books')
    else:
        form = BookForm()

    return render(request, 'books/add_book.html', {'form': form})
@login_required
def my_books(request):
    books = Book.objects.filter(owner=request.user)
    return render(request, 'books/my_books.html', {'books': books})

@login_required
def request_book(request, book_id):
    book = get_object_or_404(Book, id=book_id, status='available')

    if book.owner == request.user:
        return redirect('browse_books')

    already_requested = BookRequest.objects.filter(
        book=book,
        requester=request.user,
        status__in=['pending', 'approved']
    ).exists()

    if already_requested:
        return render(request, 'books/request_book.html', {
            'form': BookRequestForm(),
            'book': book,
            'error': 'You have already requested this book.'
        })

    if request.method == 'POST':
        form = BookRequestForm(request.POST)

        if form.is_valid():
            book_request = form.save(commit=False)
            book_request.book = book
            book_request.requester = request.user
            book_request.save()

            messages.success(
                request,
                'Your book request has been submitted successfully!'
            )

            return redirect('my_requests')

    else:
        form = BookRequestForm()

    return render(request, 'books/request_book.html', {
        'form': form,
        'book': book
    })
    
@login_required
def my_requests(request):
    requests = BookRequest.objects.filter(
        requester=request.user
    ).select_related('book')

    return render(request, 'books/my_requests.html', {
        'requests': requests
    })

@login_required
def received_requests(request):
    requests = BookRequest.objects.filter(
        book__owner=request.user
    ).select_related('book', 'requester')

    return render(request, 'books/received_requests.html', {
        'requests': requests
    })



@login_required
def update_request_status(request, request_id):
    book_request = get_object_or_404(
        BookRequest,
        id=request_id,
        book__owner=request.user
    )

    if request.method == 'POST':
        action = request.POST.get('action')

        if book_request.status == 'pending':

            if action == 'approved':
                book_request.status = 'approved'
                book_request.save()

                book = book_request.book
                book.status = 'unavailable'
                book.save()

                # Reject other pending requests for this book
                BookRequest.objects.filter(
                    book=book,
                    status='pending'
                ).exclude(
                    id=book_request.id
                ).update(status='rejected')

            elif action == 'rejected':
                book_request.status = 'rejected'
                book_request.save()

    return redirect('received_requests')
@login_required
def edit_book(request, book_id):
    book = get_object_or_404(
        Book,
        id=book_id,
        owner=request.user
    )

    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)

        if form.is_valid():
            form.save()
            return redirect('my_books')
    else:
        form = BookForm(instance=book)

    return render(request, 'books/edit_book.html', {
        'form': form,
        'book': book
    })
@login_required
def delete_book(request, book_id):
    book = get_object_or_404(
        Book,
        id=book_id,
        owner=request.user
    )

    if request.method == 'POST':
        book.delete()
        return redirect('my_books')

    return render(request, 'books/delete_book.html', {
        'book': book
    })
@login_required
def profile(request):
    my_books_count = Book.objects.filter(
        owner=request.user
    ).count()

    my_requests_count = BookRequest.objects.filter(
        requester=request.user
    ).count()

    return render(request, 'books/profile.html', {
        'my_books_count': my_books_count,
        'my_requests_count': my_requests_count,
    })

@login_required
def cancel_book_request(request, request_id):
    book_request = get_object_or_404(
        BookRequest,
        id=request_id,
        requester=request.user,
        status='pending'
    )

    if request.method == 'POST':
        book_request.delete()

    return redirect('my_requests')

@login_required
def book_details(request, book_id):
    book = get_object_or_404(
        Book,
        id=book_id,
        status='available'
    )

    return render(request, 'books/book_details.html', {
        'book': book
    })
