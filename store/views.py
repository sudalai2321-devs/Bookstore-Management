from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Book, Genre, Cart, CartItem, Order, OrderItem
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.utils import timezone

def home(request):
    featured_books = Book.objects.filter(is_active=True, is_featured=True)[:4]
    latest_books = Book.objects.filter(is_active=True).order_by('-created_at')[:4]
    return render(request, 'store/home.html', {
        'featured_books': featured_books,
        'latest_books': latest_books
    })

def book_list(request):
    query = request.GET.get('q')
    genre_slug = request.GET.get('genre')
    books = Book.objects.filter(is_active=True)
    genres = Genre.objects.all()

    if query:
        books = books.filter(title__icontains=query)
    
    if genre_slug:
        books = books.filter(genre__slug=genre_slug)

    return render(request, 'store/book_list.html', {
        'books': books,
        'genres': genres,
        'query': query,
        'current_genre': genre_slug
    })

def book_detail(request, slug):
    book = get_object_or_404(Book, slug=slug, is_active=True)
    return render(request, 'store/book_detail.html', {'book': book})

@login_required
def cart_detail(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    return render(request, 'store/cart_detail.html', {'cart': cart})

@login_required
def add_to_cart(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    cart, created = Cart.objects.get_or_create(user=request.user)
    
    cart_item, item_created = CartItem.objects.get_or_create(cart=cart, book=book)
    if not item_created:
        cart_item.quantity += 1
        cart_item.save()
    
    messages.success(request, f"{book.title} added to your cart.")
    return redirect('cart_detail')

@login_required
def update_cart(request, item_id):
    if request.method == 'POST':
        item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
        action = request.POST.get('action')
        if action == 'increase':
            item.quantity += 1
            item.save()
        elif action == 'decrease':
            if item.quantity > 1:
                item.quantity -= 1
                item.save()
            else:
                item.delete()
        elif action == 'remove':
            item.delete()
    return redirect('cart_detail')

@login_required
def checkout(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    if not cart.items.exists():
        messages.error(request, "Your cart is empty.")
        return redirect('book_list')

    if request.method == 'POST':
        address = request.POST.get('shipping_address')
        payment_method = request.POST.get('payment_method', 'Credit Card')
        
        order = Order.objects.create(
            user=request.user,
            order_id=f"ORD-{request.user.id}-{timezone.now().timestamp()}",
            total_amount=cart.get_total(),
            shipping_address=address,
            payment_method=payment_method,
            payment_status='paid' # Simulating payment
        )
        
        for item in cart.items.all():
            OrderItem.objects.create(
                order=order,
                book=item.book,
                quantity=item.quantity,
                price=item.book.get_discount_price()
            )
            # Update stock
            item.book.stock -= item.quantity
            item.book.save()
            
        cart.items.all().delete()
        messages.success(request, "Order placed successfully!")
        return redirect('home')
        
    return render(request, 'store/checkout.html', {'cart': cart})

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})
