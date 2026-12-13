from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from .models import (
    Material,
    MaterialCategory,
    ListeningTest,
    VocabTest,
    GrammarTest,
    ReadingTest,
)
from .serializers import (
    MaterialSerializer,
    MaterialCategorySerializer,
    ListeningTestSerializer,
    VocabTestSerializer,
    GrammarTestSerializer,
    ReadingTestSerializer,  # <-- Cần import thêm cái này
)


# ================== TÀI LIỆU (MATERIAL) ==================
@api_view(["GET"])
@permission_classes([AllowAny])
def api_materials(request):
    category_slug = request.GET.get("category", "").strip()

    if category_slug:
        materials = Material.objects.filter(category__slug=category_slug).order_by(
            "-id"
        )
    else:
        materials = Material.objects.all().order_by("-id")

    serializer = MaterialSerializer(materials, many=True)
    return Response(serializer.data)


@api_view(["GET"])
@permission_classes([AllowAny])
def api_material_categories(request):
    categories = MaterialCategory.objects.all()
    serializer = MaterialCategorySerializer(categories, many=True)
    return Response(serializer.data)


# ================== 1. VOCAB (TỪ VỰNG) ==================
@api_view(["GET"])
@permission_classes([AllowAny])
def api_vocab_tests(request):
    tests = VocabTest.objects.all().order_by("order")
    serializer = VocabTestSerializer(tests, many=True, context={"request": request})
    return Response(serializer.data)


# ================== 2. GRAMMAR (NGỮ PHÁP) ==================
@api_view(["GET"])
@permission_classes([AllowAny])
def api_grammar_tests(request):
    tests = GrammarTest.objects.all().order_by("order")
    serializer = GrammarTestSerializer(tests, many=True, context={"request": request})
    return Response(serializer.data)


# ================== 3. READING (ĐỌC HIỂU) ==================
@api_view(["GET"])
@permission_classes([AllowAny])
def api_reading_tests(request):
    tests = ReadingTest.objects.all().order_by("order")
    serializer = ReadingTestSerializer(tests, many=True, context={"request": request})
    return Response(serializer.data)


# ================== 4. LISTENING (NGHE HIỂU) ==================
@api_view(["GET"])
@permission_classes([AllowAny])
def api_listening_tests(request):
    # Đã sửa lại để sắp xếp theo order thay vì id
    tests = ListeningTest.objects.all().order_by("order")
    serializer = ListeningTestSerializer(tests, many=True, context={"request": request})
    return Response(serializer.data)
