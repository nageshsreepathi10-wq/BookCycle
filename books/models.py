
from django.db import models
from django.conf import settings


class Book(models.Model):

    CONDITION_CHOICES = [
        ('new', 'New'),
        ('good', 'Good'),
        ('used', 'Used'),
    ]

    TRANSACTION_CHOICES = [
        ('exchange', 'Exchange'),
        ('borrow', 'Borrow'),
        ('free', 'Free'),
    ]

    STATUS_CHOICES = [
        ('available', 'Available'),
        ('requested', 'Requested'),
        ('unavailable', 'Unavailable'),
    ]

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    title = models.CharField(max_length=200)
    author = models.CharField(max_length=150)
    subject = models.CharField(max_length=100)
    isbn = models.CharField(max_length=20, blank=True)
    description = models.TextField(blank=True)

    condition = models.CharField(
        max_length=10,
        choices=CONDITION_CHOICES,
        default='good'
    )

    transaction_type = models.CharField(
        max_length=10,
        choices=TRANSACTION_CHOICES
    )

    status = models.CharField(
        max_length=15,
        choices=STATUS_CHOICES,
        default='available'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class BookRequest(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ]

    book = models.ForeignKey(
        Book,
        on_delete=models.CASCADE,
        related_name='requests'
    )

    requester = models.ForeignKey(
        'auth.User',
        on_delete=models.CASCADE
    )

    message = models.TextField(blank=True)

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='pending'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.requester.username} - {self.book.title}"
