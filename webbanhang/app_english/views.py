from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from rest_framework import status

from .models import (
    Material,
    MaterialCategory,
    ListeningTest,
    VocabTest,
    GrammarTest,
    ReadingTest,
    TranslationEntry,
    FlashcardList,
    FlashcardItem,
)
from .serializers import (
    MaterialSerializer,
    MaterialCategorySerializer,
    ListeningTestSerializer,
    VocabTestSerializer,
    GrammarTestSerializer,
    ReadingTestSerializer,
    TranslationEntrySerializer,
    FlashcardListSerializer,
    # <-- Cần import thêm cái này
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


# ========================================================

# ================== API LUYỆN DỊCH ==================


# 1. API Lấy danh sách câu dịch (Ai cũng xem được)
@api_view(["GET"])
@permission_classes([AllowAny])
def api_translations_list(request):
    direction = request.GET.get("direction", "")

    if direction:
        entries = TranslationEntry.objects.filter(direction=direction).order_by(
            "-created_at"
        )
    else:
        entries = TranslationEntry.objects.all().order_by("-created_at")

    serializer = TranslationEntrySerializer(entries, many=True)
    return Response(serializer.data)


# 2. API Lưu câu dịch mới (Phải đăng nhập + Có kiểm tra bảo mật)
@api_view(["POST"])
@permission_classes([IsAuthenticated])
def api_translations_create(request):
    # --- LỚP 1: KIỂM TRA SỐ LƯỢNG CÂU ---
    user_entry_count = TranslationEntry.objects.filter(user=request.user).count()
    if user_entry_count >= 100:  # Giới hạn 100 câu
        return Response(
            {
                "status": "error",
                "message": "Bạn đã đạt giới hạn 100 câu dịch. Vui lòng không spam!",
            },
            status=status.HTTP_429_TOO_MANY_REQUESTS,
        )

    data = request.data
    source_text = data.get("source_text", "")
    correct_answer = data.get("correct_answer", "")
    user_translation = data.get("user_translation", "")

    # --- LỚP 2: KIỂM TRA GIỚI HẠN KÝ TỰ (Chống copy văn bản dài) ---
    if (
        len(source_text) > 1500
        or len(correct_answer) > 1500
        or len(user_translation) > 1500
    ):
        return Response(
            {
                "status": "error",
                "message": "Nội dung nhập vào không được vượt quá 500 ký tự.",
            },
            status=status.HTTP_400_BAD_REQUEST,
        )

    # --- LỚP 3: KIỂM TRA TRÙNG LẶP (Chống spam nội dung) ---
    if TranslationEntry.objects.filter(
        user=request.user, source_text=source_text
    ).exists():
        return Response(
            {"status": "error", "message": "Câu dịch này bạn đã nhập rồi!"},
            status=status.HTTP_400_BAD_REQUEST,
        )

    # --- LƯU VÀO DATABASE ---
    try:
        entry = TranslationEntry.objects.create(
            user=request.user,
            direction=data.get("direction", "VJ"),
            source_text=source_text,
            correct_answer=correct_answer,
            user_translation=user_translation,
        )
        return Response(
            {"status": "success", "id": entry.id}, status=status.HTTP_201_CREATED
        )
    except Exception as e:
        return Response(
            {"status": "error", "message": str(e)}, status=status.HTTP_400_BAD_REQUEST
        )


# ======================================================


# 1. API Lấy danh sách các bộ thẻ (Ai cũng xem được)
@api_view(["GET"])
@permission_classes([AllowAny])
def api_flashcard_lists(request):
    lists = FlashcardList.objects.all().order_by("-created_at")
    serializer = FlashcardListSerializer(lists, many=True)
    return Response(serializer.data)


# 2. API Tạo bộ thẻ mới (Phải đăng nhập)
@api_view(["POST"])
@permission_classes([IsAuthenticated])
def api_flashcard_create(request):
    import json

    list_id = request.data.get("list_id")  # Nếu có list_id thì là sửa
    title = request.data.get("title", "Bộ thẻ mới")
    image = request.FILES.get("image")
    items = json.loads(request.data.get("items", "[]"))

    if list_id:
        # --- CHẾ ĐỘ SỬA ---
        try:
            flashcard_list = FlashcardList.objects.get(id=list_id, user=request.user)
        except FlashcardList.DoesNotExist:
            return Response(
                {
                    "status": "error",
                    "message": "Không tìm thấy bộ thẻ hoặc bạn không có quyền sửa.",
                },
                status=status.HTTP_404_NOT_FOUND,
            )

        flashcard_list.title = title
        if image:
            flashcard_list.image = image
        flashcard_list.save()

        # Xóa các thẻ cũ và tạo lại theo danh sách mới
        flashcard_list.items.all().delete()
        for item in items:
            FlashcardItem.objects.create(
                flashcard_list=flashcard_list,
                word=item.get("word"),
                reading=item.get("reading", ""),
                meaning=item.get("meaning"),
                usage=item.get("usage", ""),
                example=item.get("example", ""),
            )
        return Response(
            {"status": "success", "id": flashcard_list.id}, status=status.HTTP_200_OK
        )
    else:
        # --- CHẾ ĐỘ TẠO MỚI ---
        flashcard_list = FlashcardList.objects.create(
            user=request.user, title=title, image=image
        )
        for item in items:
            FlashcardItem.objects.create(
                flashcard_list=flashcard_list,
                word=item.get("word"),
                reading=item.get("reading", ""),
                meaning=item.get("meaning"),
                usage=item.get("usage", ""),
                example=item.get("example", ""),
            )
        return Response(
            {"status": "success", "id": flashcard_list.id},
            status=status.HTTP_201_CREATED,
        )


# API Xóa bộ thẻ
@api_view(["DELETE"])
@permission_classes([IsAuthenticated])
def api_flashcard_delete(request, list_id):
    try:
        flashcard_list = FlashcardList.objects.get(id=list_id, user=request.user)
        flashcard_list.delete()
        return Response({"status": "success"}, status=status.HTTP_204_NO_CONTENT)
    except FlashcardList.DoesNotExist:
        return Response(
            {
                "status": "error",
                "message": "Không tìm thấy bộ thẻ hoặc bạn không có quyền xóa.",
            },
            status=status.HTTP_404_NOT_FOUND,
        )


# API Sửa tên bộ thẻ
@api_view(["PUT"])
@permission_classes([IsAuthenticated])
def api_flashcard_update(request, list_id):
    try:
        flashcard_list = FlashcardList.objects.get(id=list_id, user=request.user)
        flashcard_list.title = request.data.get("title", flashcard_list.title)
        flashcard_list.save()
        return Response({"status": "success"})
    except FlashcardList.DoesNotExist:
        return Response(
            {"status": "error", "message": "Không tìm thấy bộ thẻ."},
            status=status.HTTP_404_NOT_FOUND,
        )


# API Xóa 1 thẻ trong bộ
@api_view(["DELETE"])
@permission_classes([IsAuthenticated])
def api_flashcard_item_delete(request, item_id):
    try:
        item = FlashcardItem.objects.get(id=item_id, flashcard_list__user=request.user)
        item.delete()
        return Response({"status": "success"}, status=status.HTTP_204_NO_CONTENT)
    except FlashcardItem.DoesNotExist:
        return Response(
            {"status": "error", "message": "Không tìm thấy thẻ."},
            status=status.HTTP_404_NOT_FOUND,
        )


@api_view(["GET"])
@permission_classes([AllowAny])
def api_flashcard_detail(request, list_id):
    try:
        flashcard_list = FlashcardList.objects.get(id=list_id)
        serializer = FlashcardListSerializer(flashcard_list)
        return Response(serializer.data)
    except FlashcardList.DoesNotExist:
        return Response(
            {"status": "error", "message": "Không tìm thấy bộ thẻ."},
            status=status.HTTP_404_NOT_FOUND,
        )
