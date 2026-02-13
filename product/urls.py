from django.urls import path 
from .import views 

urlpatterns = [
    path('api/v1/categories/', views.CategoryListCreateView.as_view()),
    path('api/v1/categories/<int:id>/', views.CategoryDetailView.as_view()),
    path('api/v1/products/', views.ProductListCreateView.as_view()),
    path('api/v1/products/<int:id>/', views.ProductDetailView.as_view()),
    path('api/v1/reviews/', views.ReviewListCreateView.as_view()),
    path('api/v1/reviews/<int:id>/', views.ReviewDetailView.as_view()),
]
