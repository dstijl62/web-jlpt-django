from django.contrib import admin
from django.urls import path
from app_english import views as english_views
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("register/", views.register, name="register"),
    path("login/", views.loginAccount, name="login"),
    path("logout/", views.logoutAccount, name="logout"),
    path("search/", views.search, name="search"),
    path("category/", views.category, name="category"),
    path("view_detail/", views.viewdetail, name="view_detail"),
    path("cart/", views.cart, name="cart"),
    path("checkout/", views.checkout, name="checkout"),
    path("update_item/", views.updateItem, name="update_item"),
    path("delete_item/", views.deleteItem, name="delete_item"),
    # ==========================================
    # CÁC API MỚI CHO REACTJS (Tiền tố /api/)
    # ==========================================
    path("api/products/", views.api_products, name="api_products"),
    path("api/products/<int:pk>/", views.api_product_detail, name="api_product_detail"),
    path("api/categories/", views.api_categories, name="api_categories"),
    path("api/search/", views.api_search, name="api_search"),
    path("api/cart/", views.api_cart, name="api_cart"),
    path("api/cart/update/", views.api_update_item, name="api_update_item"),
    path("api/cart/delete/", views.api_delete_item, name="api_delete_item"),
    path("api/auth/login/", views.api_login, name="api_login"),
    path("api/auth/logout/", views.api_logout, name="api_logout"),
    path("api/auth/register/", views.api_register, name="api_register"),
    path("api/auth/user/", views.api_current_user, name="api_current_user"),
    # Thêm 2 đường dẫn API mới cho Library
    path("api/materials/", english_views.api_materials, name="api_materials"),
    path("api/listening/", english_views.api_listening_tests, name="api_listening"),
    path("api/vocab/", english_views.api_vocab_tests, name="api_vocab_tests"),
    path("api/grammar/", english_views.api_grammar_tests, name="api_grammar_tests"),
    path("api/reading/", english_views.api_reading_tests, name="api_reading_tests"),
    path(
        "api/translations/",
        english_views.api_translations_list,
        name="api_translations_list",
    ),
    path(
        "api/translations/create/",
        english_views.api_translations_create,
        name="api_translations_create",
    ),
    path(
        "api/flashcards/", english_views.api_flashcard_lists, name="api_flashcard_lists"
    ),
    path(
        "api/flashcards/create/",
        english_views.api_flashcard_create,
        name="api_flashcard_create",
    ),
    path(
        "api/flashcards/delete/<int:list_id>/",
        english_views.api_flashcard_delete,
        name="api_flashcard_delete",
    ),
    path(
        "api/flashcards/update/<int:list_id>/",
        english_views.api_flashcard_update,
        name="api_flashcard_update",
    ),
    path(
        "api/flashcards/item/delete/<int:item_id>/",
        english_views.api_flashcard_item_delete,
        name="api_flashcard_item_delete",
    ),
    path(
        "api/flashcards/<int:list_id>/",
        english_views.api_flashcard_detail,
        name="api_flashcard_detail",
    ),
    #
    path(
        "api/material-categories/",
        english_views.api_material_categories,
        name="api_material_categories",
    ),
]
