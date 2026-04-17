"""
Management command to seed database with sample books
"""

from django.core.management.base import BaseCommand
from django_app.models import Book


class Command(BaseCommand):
    help = 'Populate database with sample book data'

    def handle(self, *args, **options):
        books_data = [
            {
                'title': 'Python for Beginners',
                'author': 'John Smith',
                'rating': 4.5,
                'reviews': 150,
                'description': 'A comprehensive guide to learning Python programming from scratch. Perfect for beginners with no prior programming experience.',
                'summary': 'Learn Python basics including variables, loops, functions, and data structures',
                'genre': 'Programming',
                'book_url': 'https://example.com/books/python-beginners',
            },
            {
                'title': 'Machine Learning Fundamentals',
                'author': 'Jane Doe',
                'rating': 4.7,
                'reviews': 220,
                'description': 'Explore the fundamentals of machine learning with practical examples and real-world applications.',
                'summary': 'Introduction to machine learning algorithms and their practical applications',
                'genre': 'AI/ML',
                'book_url': 'https://example.com/books/ml-fundamentals',
            },
            {
                'title': 'Web Development with Django',
                'author': 'Alice Johnson',
                'rating': 4.3,
                'reviews': 180,
                'description': 'Complete guide to building web applications using Django framework. Learn best practices and design patterns.',
                'summary': 'Build scalable web applications with Django, DRF, and PostgreSQL',
                'genre': 'Web Development',
                'book_url': 'https://example.com/books/django-web',
            },
            {
                'title': 'Data Science with Pandas',
                'author': 'Bob Wilson',
                'rating': 4.6,
                'reviews': 195,
                'description': 'Master data manipulation and analysis using Pandas. Includes practical examples with real datasets.',
                'summary': 'Data analysis and manipulation using Python Pandas library',
                'genre': 'Data Science',
                'book_url': 'https://example.com/books/pandas-data',
            },
            {
                'title': 'Frontend Development with React',
                'author': 'Carol Davis',
                'rating': 4.8,
                'reviews': 310,
                'description': 'Learn modern frontend development with React. Covers components, hooks, state management, and more.',
                'summary': 'Build interactive user interfaces with React and modern JavaScript',
                'genre': 'Frontend Development',
                'book_url': 'https://example.com/books/react-frontend',
            },
            {
                'title': 'Database Design Principles',
                'author': 'David Brown',
                'rating': 4.4,
                'reviews': 140,
                'description': 'Understand database design, normalization, and optimization techniques for performance.',
                'summary': 'Learn database design, SQL, and optimization strategies',
                'genre': 'Database',
                'book_url': 'https://example.com/books/db-design',
            },
            {
                'title': 'Cloud Computing Essentials',
                'author': 'Emma Miller',
                'rating': 4.5,
                'reviews': 165,
                'description': 'Introduction to cloud computing with AWS, Azure, and GCP. Covers deployment and scaling.',
                'summary': 'Deploy applications to cloud platforms with hands-on examples',
                'genre': 'Cloud Computing',
                'book_url': 'https://example.com/books/cloud-essentials',
            },
            {
                'title': 'API Design Best Practices',
                'author': 'Frank Martinez',
                'rating': 4.6,
                'reviews': 175,
                'description': 'Design and build robust REST APIs. Covers security, versioning, and documentation.',
                'summary': 'Build secure and scalable APIs following REST principles',
                'genre': 'API Development',
                'book_url': 'https://example.com/books/api-design',
            },
        ]

        for book_data in books_data:
            book, created = Book.objects.get_or_create(
                title=book_data['title'],
                author=book_data['author'],
                defaults={
                    'rating': book_data['rating'],
                    'reviews': book_data['reviews'],
                    'description': book_data['description'],
                    'summary': book_data['summary'],
                    'genre': book_data['genre'],
                    'book_url': book_data['book_url'],
                }
            )
            if created:
                self.stdout.write(
                    self.style.SUCCESS(f'Created book: {book.title}')
                )
            else:
                self.stdout.write(
                    self.style.WARNING(f'Book already exists: {book.title}')
                )

        self.stdout.write(
            self.style.SUCCESS('Successfully populated database with sample books')
        )
