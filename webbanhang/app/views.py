from django.shortcuts import render, redirect
from django.http import HttpResponse, JsonResponse
from .models import *
import json
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.db.models import Q

# Create your views here.
# Details


def viewdetail(request):
    if request.user.is_authenticated:
        customer = request.user.customer
        order, created = Order.objects.get_or_create(customer=customer, complete=False)
        items = order.orderitem_set.all()
        cartItems = order.get_cart_items

    else:
        items = []
        order = {"get_cart_total": 0, "get_cart_items": 0}
        cartItems = order["get_cart_items"]

    product_id = request.GET.get("id", "")
    product = Product.objects.filter(id=product_id).first()
    order_item = None
    if request.user.is_authenticated and product:
        order_item = OrderItem.objects.filter(order=order, product=product).first()

    categories = Category.objects.filter(is_sub=False)
    context = {
        "items": items,
        "order": order,
        "cartItems": cartItems,
        "categories": categories,
        "product": product,
        "order_item": order_item,
    }
    return render(request, "app/viewdetail.html", context)


def category(request):
    categories = Category.objects.filter(is_sub=False)
    active_category = request.GET.get("category", "")

    if active_category:
        products = Product.objects.filter(
            Q(category__slug=active_category)
            | Q(category__sub_category__slug=active_category)
        )
    else:
        products = Product.objects.filter(category__is_sub=False)

    # update cartItems
    if request.user.is_authenticated:
        customer = request.user.customer
        order, created = Order.objects.get_or_create(customer=customer, complete=False)
        items = order.orderitem_set.all()
        cartItems = order.get_cart_items
    else:
        items = []
        order = {"get_cart_total": 0, "get_cart_items": 0}
        cartItems = order["get_cart_items"]

    context = {
        "categories": categories,
        "products": products,
        "active_category": active_category,
        "cartItems": cartItems,
    }
    return render(request, "app/category.html", context)


def search(request):
    if request.method == "POST":
        searched = request.POST["searched"]
        keys = Product.objects.filter(name__contains=searched)
    # update cartItems
    if request.user.is_authenticated:
        customer = request.user.customer
        order, created = Order.objects.get_or_create(customer=customer, complete=False)
        items = order.orderitem_set.all()
        cartItems = order.get_cart_items
    else:
        items = []
        order = {"get_cart_total": 0, "get_cart_items": 0}
        cartItems = order["get_cart_items"]

    products = Product.objects.all()
    context = {
        "searched": searched,
        "keys": keys,
        "products": products,
        "cartItems": cartItems,
    }
    return render(request, "app/search.html", context)


def register(request):

    if request.method == "POST":
        form = CreateUserForm(request.POST)
        if form.is_valid():
            user = form.save()

            Customer.objects.create(user=user, name=user.username, email=user.email)
            return redirect("login")
    else:
        form = CreateUserForm()

    context = {"form": form}
    return render(request, "app/register.html", context)


def loginAccount(request):
    if request.user.is_authenticated:
        return redirect("home")
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect("home")
        else:
            messages.info(request, "Incorrect username or password!")

    context = {}
    return render(request, "app/login.html", context)


def logoutAccount(request):
    logout(request)
    return redirect("login")


def home(request):
    if request.user.is_authenticated:
        customer, created = Customer.objects.get_or_create(user=request.user)

        order, created = Order.objects.get_or_create(customer=customer, complete=False)
        items = order.orderitem_set.all()
        cartItems = order.get_cart_items
    else:
        items = []
        order = {"get_cart_total": 0, "get_cart_items": 0}
        cartItems = order["get_cart_items"]

    categories = Category.objects.filter(is_sub=False)
    active_category = request.GET.get("category", "")
    products = []

    for p in Product.objects.all().order_by("id"):
        products.append(
            {
                "id": p.id,
                "name": p.name,
                "price": p.price,
                "ImageURL": p.ImageURL,
            }
        )

    context = {
        "products": products,
        "cartItems": cartItems,
        "categories": categories,
        "active_category": active_category,
    }
    return render(request, "app/home.html", context)


def cart(request):
    if request.user.is_authenticated:
        customer = request.user.customer
        order, created = Order.objects.get_or_create(customer=customer, complete=False)
        items = order.orderitem_set.all()
        cartItems = order.get_cart_items

    else:
        items = []
        order = {"get_cart_total": 0, "get_cart_items": 0}
        cartItems = order["get_cart_items"]

    categories = Category.objects.filter(is_sub=False)
    context = {
        "items": items,
        "order": order,
        "cartItems": cartItems,
        "categories": categories,
    }
    return render(request, "app/cart.html", context)


def checkout(request):
    if request.user.is_authenticated:
        customer = request.user.customer
        order, created = Order.objects.get_or_create(customer=customer, complete=False)
        items = order.orderitem_set.all()
        cartItems = order.get_cart_items

    else:
        items = []
        order = {"get_cart_total": 0, "get_cart_items": 0}
        cartItems = order["get_cart_items"]

    context = {"items": items, "order": order, "cartItems": cartItems}
    return render(request, "app/checkout.html", context)


def updateItem(request):
    data = json.loads(request.body)
    productId = data["productId"]
    action = data["action"]
    customer = request.user.customer
    product = Product.objects.get(id=productId)
    order, created = Order.objects.get_or_create(customer=customer, complete=False)
    orderItem, created = OrderItem.objects.get_or_create(order=order, product=product)
    if action == "add":
        orderItem.quantity += 1
    elif action == "remove":
        orderItem.quantity -= 1
    orderItem.save()
    if orderItem.quantity <= 0:
        orderItem.delete()

    return JsonResponse("added", safe=False)


def deleteItem(request):
    data = json.loads(request.body)
    productId = data["productId"]

    customer = request.user.customer
    order, created = Order.objects.get_or_create(customer=customer, complete=False)

    orderItem = OrderItem.objects.get(order=order, product_id=productId)
    orderItem.delete()

    return JsonResponse("Item deleted", safe=False)


# ========================================================
# API VIEWS CHO REACTJS (Dùng Django REST Framework)
# ========================================================
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from rest_framework import status
from django.views.decorators.csrf import csrf_exempt
from .serializers import *


# 1. API Lấy danh sách sản phẩm
@api_view(["GET"])
@permission_classes([AllowAny])
def api_products(request):
    products = Product.objects.all().order_by("id")
    serializer = ProductSerializer(products, many=True)
    return Response(serializer.data)


# 2. API Lấy chi tiết 1 sản phẩm
@api_view(["GET"])
@permission_classes([AllowAny])
def api_product_detail(request, pk):
    try:
        product = Product.objects.get(id=pk)
    except Product.DoesNotExist:
        return Response(
            {"error": "Product not found"}, status=status.HTTP_404_NOT_FOUND
        )

    serializer = ProductSerializer(product, context={"request": request})
    return Response(serializer.data)


# 3. API Lấy danh sách danh mục
@api_view(["GET"])
@permission_classes([AllowAny])
def api_categories(request):
    categories = Category.objects.filter(is_sub=False)  # Chỉ lấy danh mục cha
    serializer = CategorySerializer(categories, many=True)
    return Response(serializer.data)


# 4. API Tìm kiếm sản phẩm
@api_view(["GET"])
@permission_classes([AllowAny])
def api_search(request):
    query = request.GET.get("q", "")
    if query:
        products = Product.objects.filter(name__icontains=query)
    else:
        products = Product.objects.none()
    serializer = ProductSerializer(products, many=True)
    return Response(serializer.data)


# 5. API Lấy thông tin giỏ hàng
@api_view(["GET"])
@permission_classes([AllowAny])
def api_cart(request):
    if request.user.is_authenticated:
        customer = request.user.customer
        # Sửa dòng này
        order = Order.objects.filter(customer=customer, complete=False).first()
        if not order:
            order = Order.objects.create(customer=customer, complete=False)

        serializer = OrderSerializer(order)
        return Response(serializer.data)
    else:
        # Khách vãng lai
        return Response(
            {"id": None, "get_cart_total": 0, "get_cart_items": 0, "orderitem_set": []}
        )


# 6. API Cập nhật giỏ hàng (Thêm / Bớt)
@api_view(["POST"])
@csrf_exempt
@permission_classes([IsAuthenticated])
def api_update_item(request):
    productId = request.data.get("productId")
    action = request.data.get("action")

    customer = request.user.customer
    product = Product.objects.get(id=productId)

    # SỬA DÒNG NÀY: Dùng filter().first() để tránh lỗi MultipleObjectsReturned
    order = Order.objects.filter(customer=customer, complete=False).first()
    if not order:
        order = Order.objects.create(customer=customer, complete=False)

    orderItem, created = OrderItem.objects.get_or_create(order=order, product=product)

    if action == "add":
        orderItem.quantity += 1
    elif action == "remove":
        orderItem.quantity -= 1

    orderItem.save()
    if orderItem.quantity <= 0:
        orderItem.delete()

    return Response({"status": "success", "action": action})


# 7. API Xóa sản phẩm khỏi giỏ hàng
@api_view(["POST"])
@csrf_exempt
@permission_classes([IsAuthenticated])
def api_delete_item(request):
    productId = request.data.get("productId")
    customer = request.user.customer

    # Sửa dòng này
    order = Order.objects.filter(customer=customer, complete=False).first()
    if order:
        orderItem = OrderItem.objects.filter(order=order, product_id=productId).first()
        if orderItem:
            orderItem.delete()

    return Response({"status": "deleted"})


# 8. API Đăng nhập
@api_view(["POST"])
@csrf_exempt
@permission_classes([AllowAny])
def api_login(request):
    username = request.data.get("username")
    password = request.data.get("password")
    user = authenticate(request, username=username, password=password)
    if user is not None:
        login(request, user)
        return Response({"status": "success", "user": UserSerializer(user).data})
    return Response(
        {"status": "error", "message": "Sai tài khoản hoặc mật khẩu"},
        status=status.HTTP_401_UNAUTHORIZED,
    )


# 9. API Đăng xuất
@api_view(["POST"])
@csrf_exempt
@permission_classes([IsAuthenticated])
def api_logout(request):
    logout(request)
    return Response({"status": "logged out"})


# 10. API Đăng ký
@api_view(["POST"])
@csrf_exempt
@permission_classes([AllowAny])
def api_register(request):
    form = CreateUserForm(request.data)
    if form.is_valid():
        user = form.save()
        Customer.objects.create(user=user, name=user.username, email=user.email)
        return Response({"status": "registered"}, status=status.HTTP_201_CREATED)
    return Response(form.errors, status=status.HTTP_400_BAD_REQUEST)


# 11. API Lấy thông tin User hiện tại (Dùng để kiểm tra trạng thái đăng nhập)
@api_view(["GET"])
@permission_classes([AllowAny])
def api_current_user(request):
    if request.user.is_authenticated:
        return Response(
            {
                "is_authenticated": True,
                "user": UserSerializer(request.user).data,
                "cart_items": (
                    request.user.customer.order_set.filter(complete=False)
                    .first()
                    .get_cart_items
                    if request.user.customer.order_set.filter(complete=False).exists()
                    else 0
                ),
            }
        )
    return Response({"is_authenticated": False, "user": None, "cart_items": 0})
