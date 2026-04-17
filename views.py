from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Book
from .serializers import BookSerializer
from .rag import query_rag
from rest_framework.decorators import api_view

# GET all books
class BookList(APIView):
    def get(self, request):
        books = Book.objects.all()
        serializer = BookSerializer(books, many=True)
        return Response(serializer.data)

# GET single book
class BookDetail(APIView):
    def get(self, request, pk):
        try:
            book = Book.objects.get(pk=pk)
        except Book.DoesNotExist:
            return Response({"error": "Book not found"}, status=404)

        serializer = BookSerializer(book)
        return Response(serializer.data)
    
@api_view(['POST'])
def ask_question(request):
    question = request.data.get("question")

    if not question:
        return Response({"error": "No question provided"}, status=400)

    answer = query_rag(question)

    return Response({
        "question": question,
        "answer": answer
    })

@api_view(['POST'])
def recommend(request):
    title = request.data.get("title")

    if not title:
        return Response({"error": "No title provided"}, status=400)

    from .rag import recommend_books

    result = recommend_books(title)

    return Response({
        "input": title,
        "recommendation": result
    })