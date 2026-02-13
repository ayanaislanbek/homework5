from rest_framework.decorators import api_view
from rest_framework.response import Response 
from rest_framework import status
from .models import Category,Product,Review 
from .serializers import (  CategoryListSerializer,  CategoryDetailSerializer,
    ProductListSerializer, ProductDetailSerializer,
    ReviewListSerializer, ReviewDetailSerializer,
    CategoryValidateSerializer, ProductValidateSerializer,
    ReviewValidateSerializer)
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView



@api_view(['GET', 'POST'])
def categories_api_view(request):
    if request.method == 'GET':
        category = Category.objects.all()
        data = CategoryListSerializer(category,many=True).data 
        return Response(data=data)
    
    elif request.method == 'POST':
       serializer = CategoryValidateSerializer(data=request.data)
       if not serializer.is_valid():
          return Response(status=status.HTTP_400_BAD_REQUEST, data=serializer.errors)
       name = serializer.validated_data.get('name')

       category = Category.objects.create(
          name=name)
       return Response(status=status.HTTP_201_CREATED)
       




class CategoryDetailAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Category.objects.all()
    serializer_class=CategoryDetailSerializer
    lookup_field = 'id'



# @api_view(['GET','PUT','DELETE'])
# def category_detail_api_view(request,id):
#     try:
#      category = Category.objects.get(id=id)
#     except:
#        return Response(status=status.HTTP_404_NOT_FOUND)
#     if request.method =='GET':
#         data = CategoryDetailSerializer(category, many=False).data 
#         return Response(data=data)
    
#     elif request.method =='PUT':
#        serializer = CategoryValidateSerializer(data=request.data)
#        if not serializer.is_valid():
#           return Response(status=status.HTTP_400_BAD_REQUEST, data=serializer.errors)
#        category.name = serializer.validated_data.get('name')
#        category.save()
#        return Response(status=status.HTTP_201_CREATED,data=CategoryDetailSerializer(category).data)
    
#     elif request.method =='DELETE':
#        category.delete()
#        return Response(status=status.HTTP_204_NO_CONTENT)





@api_view(['GET', 'POST'])
def products_api_view(request):
    if request.method == 'GET':
        products = Product.objects.all()
        data = ProductListSerializer(products, many=True)
        return Response(data=data)

    elif request.method == 'POST':
        serializer = ProductValidateSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
        
        title=serializer.validated_data.get('title'),
        description=serializer.validated_data.get('description'),
        price=serializer.validated_data.get('price'),
        category_id=serializer.validated_data.get('category_id')
         
        product = Product.objects.create(
                 title=title,
                 description=description,
                 price=price,
                 category_id=category_id)
         
        return Response(status=status.HTTP_201_CREATED, data=ProductDetailSerializer(product).data)





@api_view(['GET', 'PUT'])
def product_detail_api_view(request,id):
    try:
     product = Product.objects.get(id=id)
    except:
       return Response(status=status.HTTP_404_NOT_FOUND)
    if request.method =='GET':
      data = ProductDetailSerializer(product, many=False).data 
      return Response(data=data)
    
    elif request.method == 'PUT':
     serializer = ProductDetailSerializer(data=request.data)
     if not serializer.is_valid():
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
     
     product.title=serializer.validated_data.get('title')
     product.description=serializer.validated_data.get('description')
     product.price=serializer.validated_data.get('price')
     product.category_id = serializer.validated_data.get('category_id')

     product.save()
     return Response(status=status.HTTP_201_CREATED,data=ProductDetailSerializer(product).data)





@api_view(['GET','POST'])
def reviews_api_view(request):
   if request.method == 'GET':
      reviews = Review.objects.all()
      data=ReviewListSerializer(reviews,many=True).data
      return Response(data=data)
   
   elif request.method == 'POST':
      serializer = ReviewValidateSerializer(data=request.data)
      if not serializer.is_valid():
          return Response(status=status.HTTP_400_BAD_REQUEST, data=serializer.errors)

      text=serializer.validated_data.get('text')
      product_id=serializer.validated_data.get('product_id')
      stars=serializer.validated_data.get('stars')
   
      reviews=Review.objects.create(
         text=text,
         product_id=product_id,
         stars=stars)

      return Response(status=status.HTTP_201_CREATED,data=ReviewDetailSerializer(reviews).data)






@api_view(['GET','PUT'])
def review_detail_view(request,id):
   try:
    review = Review.objects.get(id=id)
   except:
      return Response(status=status.HTTP_404_NOT_FOUND)
   if request.method =='GET':
      data = ReviewDetailSerializer(review, many=False).data
      return Response(data=data)
   
   elif request.method =='PUT':
     serializer = ReviewValidateSerializer(data=request.data)
     if not serializer.is_valid():
          return Response(status=status.HTTP_400_BAD_REQUEST, data=serializer.errors)
     
     review.text = serializer.validated_data.get('text')
     review.product_id = serializer.validated_data.get('product_id')
     review.stars = serializer.validated_data.get('stars')

     review.save()
     return Response(status=status.HTTP_201_CREATED,data=ReviewDetailSerializer(review).data)