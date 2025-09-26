from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from .models import *
from .serializers import *
from .filters import *
from .pagination import *


@api_view(['GET','POST'])
def books(request):
    if request.method == "POST":
        serializer = BookSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

    if request.method=="GET":
        book = Book.objects.all()
        book = author_genre_filter(book,request.GET)
        paginator = CustomPagination()
        paginated_products = paginator.paginate_queryset(book,request)
        serializer = BookSerializer(paginated_products,many=True)
        return Response(serializer.data)

@api_view(['GET',"PUT","DELETE"])
def book_actions(request,pk):
    try:
        book = Book.objects.get(pk=pk)
    except Book.DoesNotExist:
        return Response({"error":'Product Not Found'},status=status.HTTP_404_NOT_FOUND)
    
    if request.method=="GET":
        try:
            book = Book.objects.get(pk=pk)
            serializer = BookSerializer(book)
            return Response(serializer.data)
        except Book.DoesNotExist:
            return Response({"error":'Product Not Found'},status=status.HTTP_404_NOT_FOUND)

    if request.method=="PUT":
        serializer = BookSerializer(book, data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

    if request.method=="DELETE":
        book.delete()
        return Response({"Message": "Book deleted"},status=status.HTTP_204_NO_CONTENT)