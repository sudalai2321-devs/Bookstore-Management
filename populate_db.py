import os
import django
import random
from datetime import date
from django.utils import timezone
from django.core.files import File
from urllib.request import urlopen
from tempfile import NamedTemporaryFile

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'bookstore.settings')
django.setup()

from store.models import Author, Genre, Book

def create_sample_data():
    print("Creating Genres...")
    genres_data = [
        {'name': 'Science Fiction', 'slug': 'science-fiction', 'description': 'Imaginative and futuristic concepts.'},
        {'name': 'Fantasy', 'slug': 'fantasy', 'description': 'Magical and supernatural phenomena.'},
        {'name': 'Mystery', 'slug': 'mystery', 'description': 'Crimes and secrets to be solved.'},
        {'name': 'Non-Fiction', 'slug': 'non-fiction', 'description': 'Informative and factual content.'},
    ]
    genres = []
    for gd in genres_data:
        g, _ = Genre.objects.get_or_create(slug=gd['slug'], defaults=gd)
        genres.append(g)

    print("Creating Authors...")
    authors_data = [
        {'name': 'Arthur C. Clarke', 'bio': 'Famous Sci-Fi author.'},
        {'name': 'J.R.R. Tolkien', 'bio': 'Creator of Middle Earth.'},
        {'name': 'Agatha Christie', 'bio': 'Queen of Mystery.'},
        {'name': 'Carl Sagan', 'bio': 'Astronomer and science communicator.'},
    ]
    authors = []
    for ad in authors_data:
        a, _ = Author.objects.get_or_create(name=ad['name'], defaults=ad)
        authors.append(a)

    print("Creating Books...")
    books_data = [
        {
            'title': '2001: A Space Odyssey',
            'slug': '2001-space-odyssey',
            'author': authors[0],
            'genre': genres[0],
            'isbn': '9780451452733',
            'description': 'A classic science fiction novel about human evolution and space exploration.',
            'price': 15.99,
            'stock': 50,
            'pages': 296,
            'is_featured': True,
            'image_url': 'https://covers.openlibrary.org/b/id/8258671-L.jpg'
        },
        {
            'title': 'The Hobbit',
            'slug': 'the-hobbit',
            'author': authors[1],
            'genre': genres[1],
            'isbn': '9780547928227',
            'description': 'A fantasy novel and children\'s book by English author J. R. R. Tolkien.',
            'price': 12.99,
            'stock': 100,
            'pages': 310,
            'is_featured': True,
            'image_url': 'https://covers.openlibrary.org/b/id/8406786-L.jpg'
        },
        {
            'title': 'Murder on the Orient Express',
            'slug': 'murder-orient-express',
            'author': authors[2],
            'genre': genres[2],
            'isbn': '9780062073501',
            'description': 'A detective novel by Agatha Christie featuring the Belgian detective Hercule Poirot.',
            'price': 9.99,
            'discount_price': 7.99,
            'stock': 30,
            'pages': 274,
            'is_featured': False,
            'image_url': 'https://covers.openlibrary.org/b/id/10521270-L.jpg'
        },
        {
            'title': 'Cosmos',
            'slug': 'cosmos',
            'author': authors[3],
            'genre': genres[3],
            'isbn': '9780345331359',
            'description': 'A popular science book by astronomer and Pulitzer Prize-winning author Carl Sagan.',
            'price': 18.99,
            'stock': 20,
            'pages': 365,
            'is_featured': True,
            'image_url': 'https://covers.openlibrary.org/b/id/8226053-L.jpg'
        },
        {
            'title': 'Childhood\'s End',
            'slug': 'childhoods-end',
            'author': authors[0],
            'genre': genres[0],
            'isbn': '9780345347954',
            'description': 'A science fiction novel by British writer Arthur C. Clarke.',
            'price': 14.50,
            'stock': 15,
            'pages': 212,
            'is_featured': False,
            'image_url': 'https://covers.openlibrary.org/b/id/8263152-L.jpg'
        }
    ]

    for bd in books_data:
        image_url = bd.pop('image_url')
        book, created = Book.objects.get_or_create(slug=bd['slug'], defaults=bd)
        
        if created and image_url:
            try:
                print(f"Downloading image for {book.title}...")
                img_temp = NamedTemporaryFile(delete=True)
                img_temp.write(urlopen(image_url).read())
                img_temp.flush()
                book.image.save(f"{book.slug}.jpg", File(img_temp))
            except Exception as e:
                print(f"Failed to download image for {book.title}: {e}")

    print("Data population complete!")

if __name__ == '__main__':
    create_sample_data()
