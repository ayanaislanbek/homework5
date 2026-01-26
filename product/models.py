from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Category'
        verbose_name_plural = 'Category'




class Product(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=7, decimal_places=2, default=0.00)
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='products'
    )

    def __str__(self):
        return f'{self.title}: {self.category}'

    class Meta:
        verbose_name = 'Product'
        verbose_name_plural = 'Product'




class Review(models.Model):
    text = models.TextField()
    product = models.ForeignKey(Product, on_delete=models.CASCADE,  related_name='reviews')

    def __str__(self):
        return f'{self.text}...{self.product}'
    
    class Meta:
        verbose_name = 'Review'
        verbose_name_plural = 'Review'