from django.urls import path
from . import views

urlpatterns = [

    # ============================
    # HOME PAGE (Categories Only)
    # ============================
    path("", views.home, name="home"),

    # ============================
    # MAIN CATEGORY PAGE
    # Men / Women / Kids
    # ============================
    path(
        "category/<str:category>/",
        views.main_category_page,
        name="main_category"
    ),

    # ============================
    # SUBCATEGORY PRODUCTS PAGE
    # Men/Women → Tshirt/Saree
    # ============================
    path(
        "category/<str:category>/<str:subcat>/",
        views.subcategory_products,
        name="subcategory_products"
    ),

    # ============================
    # KIDS CHILD PRODUCTS PAGE
    # Boy/Girl → Tshirt etc
    # ============================
    path(
        "kids/<str:subcat>/<str:child>/",
        views.kids_products,
        name="kids_products"
    ),

    # ============================
    # PRODUCT DETAIL PAGE
    # ============================
    path(
        "product/<int:id>/",
        views.product_detail,
        name="product_detail"
    ),

    # ============================
    # CART + REMOVE
    # ============================
    path("cart/", views.cart_page, name="cart"),
    path("add-to-cart/<int:id>/", views.add_to_cart, name="add_to_cart"),

    # ✅ Remove from cart
    path("remove/<int:id>/", views.remove_from_cart, name="remove_from_cart"),

    # ============================
    # CHECKOUT + SUCCESS
    # ============================
    path("checkout/", views.checkout, name="checkout"),

    path("success/", views.order_success, name="order_success"),
    path("search/", views.search_products, name="search_products"),

]
