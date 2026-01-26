from rest_framework.decorators import api_view
from rest_framework.response import Response 
from rest_framework import status
from .models import Category,Product,Review 
from .serializers import (  CategoryListSerializer,  CategoryDetailSerializer,
    ProductListSerializer, ProductDetailSerializer,
    ReviewListSerializer, ReviewDetailSerializer
)



@api_view(['GET'])
def categories_api_view(request):
    category = Category.objects.all()
    data = CategoryListSerializer(category,many=True).data 
    return Response(data=data)



@api_view(['GET'])
def category_detail_api_view(request,id):
    try:
     category = Category.objects.get(id=id)
    except:
       return Response(status=status.HTTP_404_NOT_FOUND)
    data = CategoryDetailSerializer(category, many=False).data 
    return Response(data=data)




@api_view(['GET'])
def products_api_view(request):
    products = Product.objects.all()
    data = ProductListSerializer(products,many=True).data 
    return Response(data=data)



@api_view(['GET'])
def product_detail_api_view(request,id):
    try:
     product = Product.objects.get(id=id)
    except:
       return Response(status=status.HTTP_404_NOT_FOUND)
    data = ProductDetailSerializer(product, many=False).data 
    return Response(data=data)



@api_view(['GET'])
def reviews_api_view(request):
   reviews = Review.objects.all()
   data=ReviewListSerializer(reviews,many=True).data
   return Response(data=data)


@api_view(['GET'])
def review_detail_view(request,id):
   try:
    review = Review.objects.get(id=id)
   except:
      return Response(status=status.HTTP_404_NOT_FOUND)
   data = ReviewDetailSerializer(review, many=False).data
   return Response(data=data)