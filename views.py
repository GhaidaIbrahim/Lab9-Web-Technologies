from django.shortcuts import render
from .models import Book
from django.db.models import Q
from django.db.models import Count, Sum, Avg, Max, Min
from django.db.models import Count
from .models import Address, Student
from django.db.models import Sum, F, FloatField
from django.db.models import Sum
from .models import Book, Publisher, Author 
from django.db.models import Min
def index(request):
    return render(request, "index.html") 
def list_books(request):
    return render(request, 'list_books.html')
def viewbook(request, bookId):
    return render(request, 'one_book.html')
def aboutus(request):
    return render(request, 'aboutus.html')
def search(request):
    return render(request, 'blog/search.html')
def __getBooksList():
    book1 = {'id':12344321, 'title':'Continuous Delivery', 'author':'J.Humble and D. Farley'}
    book2 = {'id':56788765,'title':'Reversing: Secrets of Reverse Engineering', 'author':'E. Eilam'}
    book3 = {'id':43211234, 'title':'The Hundred-Page Machine Learning Book', 'author':'Andriy Burkov'}
    return [book1, book2, book3]
def search(request):
    if request.method == "POST":
        string = request.POST.get('keyword').lower()
        isTitle = request.POST.get('option1')
        isAuthor = request.POST.get('option2')
        # now filter
        books = __getBooksList()
        newBooks = []
        for item in books:
            contained = False
            if isTitle and string in item['title'].lower(): contained = True
            if not contained and isAuthor and string in item['author'].lower():contained = True
            
            if contained: newBooks.append(item)
        
        return render(request, 'blog/bookList.html', {'books':newBooks})

def some_view_function(request):
    mybook = Book(title = 'Continuous Delivery', author = 'J.Humble and D. Farley', edition = 1)
    mybook.save()
    return render(request, 'blog/search.html')
def simple_query(request):
    mybooks=Book.objects.filter(title__icontains='and')
    return render(request, 'blog/bookList.html', {'books':mybooks})

def lookup_query(request):
    mybooks = Book.objects.filter(author__isnull=False).filter(title__icontains='and').filter(edition__gte=2).exclude(price__lte=100)[:10]
    
    if len(mybooks) >= 1:
        return render(request, 'blog/bookList.html', {'books': mybooks})
    else:
        return render(request, 'index.html')
def lab8_task1(request):
    mybooks = Book.objects.filter(Q(price__lte=80))
    return render(request, 'blog/bookList.html', {'books': mybooks})

def lab8_task2(request):
    mybooks = Book.objects.filter(
        Q(edition__gt=3) & (Q(title__icontains='qu') | Q(author__icontains='qu')))
    return render(request, 'blog/bookList.html', {'books': mybooks})
def lab8_task3(request):
    mybooks = Book.objects.filter(
        ~Q(edition__gt=3) & (~Q(title__icontains='qu') | ~Q(author__icontains='qu')))
    return render(request, 'blog/bookList.html', {'books': mybooks})

def lab8_task4(request):
    mybooks = Book.objects.all().order_by('title')
    return render(request, 'blog/bookList.html', {'books': mybooks})
def lab8_task5(request):
    stats = Book.objects.aggregate(
        total_books=Count('id'),
        total_price=Sum('price'),
        avg_price=Avg('price'),
        max_price=Max('price'),
        min_price=Min('price'))
    return render(request, 'blog/bookStats.html', {'stats': stats})

def lab8_task7(request):
    city_stats = Address.objects.annotate(student_count=Count('student'))
    return render(request, 'blog/cityStats.html', {'city_stats': city_stats})
def lab9_task1(request):
    total_inventory = Book.objects.aggregate(total=Sum('quantity'))['total']
    if not total_inventory or total_inventory == 0:
        total_inventory = 1 
    books = Book.objects.annotate(
        availability_pct=(F('quantity') * 100.0 / total_inventory))
    return render(request, 'blog/lab9_task1.html', {'books': books, 'total': total_inventory})

def lab9_task2(request):
    publishers = Publisher.objects.annotate(total_stock=Sum('book__quantity'))
    return render(request, 'blog/lab9_task2.html', {'publishers': publishers})

def lab9_task3(request):
    publishers = Publisher.objects.annotate(oldest_book_date=Min('book__pubdate'))
    return render(request, 'blog/lab9_task3.html', {'publishers': publishers})

def lab9_task4(request):
    publishers = Publisher.objects.annotate(
        average_price=Avg('book__price'),
        min_price=Min('book__price'),
        max_price=Max('book__price'))
    return render(request, 'blog/lab9_task4.html', {'publishers': publishers})


def lab9_task5(request):
    publishers = Publisher.objects.annotate(
        high_rated_count=Count('book', filter=Q(book__rating__gte=4)))
    return render(request, 'blog/lab9_task5.html', {'publishers': publishers})

def lab9_task6(request):
    publishers = Publisher.objects.annotate(
        filtered_books_count=Count(
            'book',
            filter=Q(book__price__gt=50) & 
                   Q(book__quantity__lt=5) & 
                   Q(book__quantity__gte=1)))
    return render(request, 'blog/lab9_task6.html', {'publishers': publishers})