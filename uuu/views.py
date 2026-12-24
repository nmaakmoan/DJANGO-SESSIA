from django.shortcuts import get_object_or_404, render

from .models import Author, Book


def book_list(request):
    books = Book.objects.select_related("author").order_by("title")
    query = request.GET.get("q", "").strip()
    if query:
        books = books.filter(title__icontains=query)

    return render(request, "uuu/book_list.html", {"books": books, "query": query})


def author_detail(request, pk):
    author = get_object_or_404(Author, pk=pk)
    books = author.books.all().order_by("title")
    return render(
        request,
        "uuu/author_detail.html",
        {"author": author, "books": books},
    )
