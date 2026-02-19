from django.db import models
from django.contrib.auth.models import User


# ============================
# PRODUCT MODEL
# ============================

class Product(models.Model):

    MAIN_CATEGORY_CHOICES = [
        ("Men", "Men"),
        ("Women", "Women"),
        ("Kids", "Kids"),
    ]

    SUB_CATEGORY_CHOICES = [

        # Men
        ("Tshirt", "Tshirt"),
        ("Shirt", "Shirt"),
        ("Pant", "Pant"),
        ("Shorts", "Shorts"),
        ("Trousers", "Trousers"),
        ("Men_Accessories", "Men Accessories"),

        # Women
        ("Saree", "Saree"),
        ("Chudithar", "Chudithar"),
        ("Tops", "Tops"),
        ("Women_Pants", "Women Pants"),
        ("Women_Accessories", "Women Accessories"),

        # Kids
        ("Boy", "Boy"),
        ("Girl", "Girl"),
    ]

    CHILD_CATEGORY_CHOICES = [

        # Boy Items
        ("boy-tshirt", "Boy Tshirt"),
        ("boy-shirt", "Boy Shirt"),
        ("boy-pant", "Boy Pant"),
        ("boy-trouser", "Boy Trouser"),
        ("boy-accessories", "Boy Accessories"),

        # Girl Items
        ("girl-frock", "Girl Frock"),
        ("girl-top", "Girl Top"),
        ("girl-skirt", "Girl Skirt"),
        ("girl-pant", "Girl Pant"),
        ("girl-accessories", "Girl Accessories"),
    ]

    name = models.CharField(max_length=200)
    price = models.IntegerField()
    description = models.TextField()
    image = models.ImageField(upload_to="products/")

    # ✅ NEW FIELD: Colour
    color = models.CharField(max_length=50, blank=True, null=True)

    main_category = models.CharField(
        max_length=20,
        choices=MAIN_CATEGORY_CHOICES
    )

    sub_category = models.CharField(
        max_length=50,
        choices=SUB_CATEGORY_CHOICES
    )

    child_category = models.CharField(
        max_length=100,
        choices=CHILD_CATEGORY_CHOICES,
        blank=True,
        null=True
    )

    def __str__(self):
        return self.name


# ============================
# CART ITEM MODEL
# ============================

class CartItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1)

    def __str__(self):
        return f"{self.product.name} ({self.quantity})"


# ============================
# ORDER MODEL
# ============================

class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    total_price = models.IntegerField()

    payment_method = models.CharField(max_length=50, blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order #{self.id} by {self.user.username}"


# ============================
# ORDER ITEM MODEL
# ============================

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1)

    def __str__(self):
        return f"{self.product.name} ({self.quantity})"
