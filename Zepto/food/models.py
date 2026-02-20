# from django.db import models

# class Product(models.Model):
#     name = models.CharField(max_length=200)
#     price = models.IntegerField()
#     image = models.ImageField(upload_to="products/")
#     description = models.TextField()

#     def __str__(self):
#         return self.name

from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=200)
    price = models.IntegerField()
    image = models.ImageField(upload_to="products/")
    description = models.TextField()

    def __str__(self):
        return self.name


# class Cart(models.Model):
#     product = models.ForeignKey(Product, on_delete=models.CASCADE)
#     quantity = models.IntegerField(default=1)

#     def __str__(self):
#         return f"{self.product.name} ({self.quantity})"
    

# class Order(models.Model):
#     product = models.ForeignKey(Product, on_delete=models.CASCADE)
#     quantity = models.IntegerField()
#     total_price = models.IntegerField()
#     address = models.TextField()
#     created_at = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return self.product.name


from django.contrib.auth.models import User

class Cart(models.Model):
    user = models.ForeignKey(User,
            on_delete=models.CASCADE)
    product = models.ForeignKey(Product,
            on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1)


class Order(models.Model):
    user = models.ForeignKey(User,
            on_delete=models.CASCADE)
    product = models.ForeignKey(Product,
            on_delete=models.CASCADE)
    quantity = models.IntegerField()
    total_price = models.IntegerField()
    address = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)



