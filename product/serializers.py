from rest_framework import serializers
from .models import Category,Product,Review 

class CategoryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = 'name products_count'.split()
        


class CategoryDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'




class ProductListSerializer(serializers.ModelSerializer):
    reviews = serializers.SerializerMethodField()
    class Meta:
        model = Product
        fields = 'title description category reviews'.split()  

    def get_reviews(self, product):
        return [i.text for i in product.reviews.all()]




class ProductDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'



class ReviewListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = 'text product stars'.split()



class ReviewDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = '__all__'

