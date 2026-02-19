from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required

from .models import Product, CartItem, Order, OrderItem


# ============================
# HOME PAGE
# ============================

def home(request):
    return render(request, "store/home.html")


# ============================
# MAIN CATEGORY PAGE
# ============================

def main_category_page(request, category):

    subcategories = []

    if category == "Men":
        subcategories = [
            "Tshirt", "Shirt", "Pant",
            "Shorts", "Trousers", "Men_Accessories"
        ]

    elif category == "Women":
        subcategories = [
            "Saree", "Chudithar", "Tops",
            "Women_Pants", "Women_Accessories"
        ]

    elif category == "Kids":
        subcategories = ["Boy", "Girl"]

    return render(request, "store/subcategories.html", {
        "category": category,
        "subcategories": subcategories
    })


# ============================
# FILTER FUNCTION (Reusable)
# ============================

def apply_filters(request, products):

    # ✅ Search Filter
    search_query = request.GET.get("q")
    if search_query:
        products = products.filter(name__icontains=search_query)

    # ✅ Price Filter
    min_price = request.GET.get("min")
    max_price = request.GET.get("max")

    if min_price:
        products = products.filter(price__gte=min_price)

    if max_price:
        products = products.filter(price__lte=max_price)

    # ✅ Colour Filter
    color = request.GET.get("color")
    if color and color != "All":
        products = products.filter(color__iexact=color)

    # ✅ Sort Filter
    sort = request.GET.get("sort")
    if sort == "low":
        products = products.order_by("price")

    elif sort == "high":
        products = products.order_by("-price")

    return products


# ============================
# SUBCATEGORY PRODUCTS PAGE
# ============================

def subcategory_products(request, category, subcat):

    # Kids special case → show child categories
    if category == "Kids":

        child_subcategories = []

        if subcat == "Boy":
            child_subcategories = [
                "boy-tshirt", "boy-shirt",
                "boy-pant", "boy-trouser",
                "boy-accessories"
            ]

        elif subcat == "Girl":
            child_subcategories = [
                "girl-frock", "girl-top",
                "girl-skirt", "girl-pant",
                "girl-accessories"
            ]

        return render(request, "store/kids_child.html", {
            "category": category,
            "subcat": subcat,
            "child_subcategories": child_subcategories
        })

    # ✅ Normal Men/Women Products
    products = Product.objects.filter(
        main_category=category,
        sub_category=subcat
    )

    # ✅ Apply Filters
    products = apply_filters(request, products)

    return render(request, "store/products_list.html", {
        "category": category,
        "subcat": subcat,
        "products": products
    })


# ============================
# KIDS PRODUCTS PAGE
# ============================

def kids_products(request, subcat, child):

    products = Product.objects.filter(
        main_category="Kids",
        sub_category=subcat,
        child_category=child
    )

    # ✅ Apply Filters
    products = apply_filters(request, products)

    return render(request, "store/products_list.html", {
        "category": "Kids",
        "subcat": child,
        "products": products
    })


# ============================
# PRODUCT DETAIL PAGE
# ============================

def product_detail(request, id):

    product = get_object_or_404(Product, id=id)

    return render(request, "store/product_detail.html", {
        "product": product
    })


# ============================
# ADD TO CART
# ============================

@login_required
def add_to_cart(request, id):

    product = get_object_or_404(Product, id=id)

    cart_item, created = CartItem.objects.get_or_create(
        user=request.user,
        product=product
    )

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect("cart")


# ============================
# CART PAGE
# ============================

@login_required
def cart_page(request):

    cart_items = CartItem.objects.filter(user=request.user)

    total = sum(item.product.price * item.quantity for item in cart_items)

    return render(request, "store/cart.html", {
        "cart_items": cart_items,
        "total": total
    })


# ============================
# REMOVE FROM CART
# ============================

@login_required
def remove_from_cart(request, id):

    item = get_object_or_404(CartItem, id=id, user=request.user)
    item.delete()

    return redirect("cart")


# ============================
# CHECKOUT PAGE
# ============================

@login_required
def checkout(request):

    cart_items = CartItem.objects.filter(user=request.user)
    total = sum(item.product.price * item.quantity for item in cart_items)

    if request.method == "POST":

        payment_method = request.POST.get("payment")

        order = Order.objects.create(
            user=request.user,
            total_price=total,
            payment_method=payment_method
        )

        for item in cart_items:
            OrderItem.objects.create(
                order=order,
                product=item.product,
                quantity=item.quantity
            )

        cart_items.delete()

        return redirect("order_success")

    return render(request, "store/checkout.html", {
        "cart_items": cart_items,
        "total": total
    })


# ============================
# ORDER SUCCESS PAGE
# ============================

@login_required
def order_success(request):
    return render(request, "store/order_success.html")


# ============================
# GLOBAL SEARCH PAGE
# ============================

def search_products(request):

    products = Product.objects.all()

    # ✅ Apply Filters Globally
    products = apply_filters(request, products)

    return render(request, "store/products_list.html", {
        "category": "Search Results",
        "subcat": request.GET.get("q", ""),
        "products": products
    })
