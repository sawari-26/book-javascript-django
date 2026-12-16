from django.test import TestCase
from .models import Book


class BookModelTest(TestCase):

    def setUp(self):
        self.book = Book.objects.create(
            book_name="Python Programming",
            author="John",
            publisher="ABC Publications",
            year=2025
        )

    def test_book_creation(self):
        self.assertEqual(self.book.book_name, "Python Programming")

    def test_book_author(self):
        self.assertEqual(self.book.author, "John")

    def test_book_publisher(self):
        self.assertEqual(self.book.publisher, "ABC Publications")

    def test_book_year(self):
        self.assertEqual(self.book.year, 2025)

    def test_string_representation(self):
        self.assertEqual(str(self.book), "Python Programming")