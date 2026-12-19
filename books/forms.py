
from django import forms
from .models import Book

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = [
            'title',
            'author',
            'subject',
            'isbn',
            'description',
            'condition',
            'transaction_type',
        ]

from .models import BookRequest

class BookRequestForm(forms.ModelForm):
    class Meta:
        model = BookRequest
        fields = ['message']
        widgets = {
            'message': forms.Textarea(attrs={
                'placeholder': 'Why do you need this book?',
                'rows': 4
            })
        }
