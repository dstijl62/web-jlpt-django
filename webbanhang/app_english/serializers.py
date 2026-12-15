from rest_framework import serializers
from .models import (
    Material,
    MaterialCategory,
    VocabTest,
    VocabMondai,
    VocabQuestion,
    GrammarTest,
    GrammarMondai,
    GrammarQuestion,
    ReadingTest,
    ReadingMondai,
    ReadingQuestion,
    ListeningTest,
    ListeningMondai,
    ListeningQuestion,
    TranslationEntry,
    FlashcardList,
    FlashcardItem,
)


# ================== TÀI LIỆU (MATERIAL) ==================
class MaterialCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = MaterialCategory
        fields = ["id", "name", "slug"]


class MaterialSerializer(serializers.ModelSerializer):
    category = MaterialCategorySerializer(read_only=True)
    ImageURL = serializers.CharField(read_only=True)

    class Meta:
        model = Material
        fields = ["id", "title", "description", "download_link", "ImageURL", "category"]


# ================== 1. VOCAB (TỪ VỰNG) ==================
class VocabQuestionSerializer(serializers.ModelSerializer):
    class Meta:
        model = VocabQuestion
        fields = "__all__"


class VocabMondaiSerializer(serializers.ModelSerializer):
    questions = serializers.SerializerMethodField()

    class Meta:
        model = VocabMondai
        fields = ["id", "mondai_number", "instruction", "passage", "questions"]

    def get_questions(self, obj):
        questions = obj.questions.all().order_by("order")
        return VocabQuestionSerializer(questions, many=True).data


class VocabTestSerializer(serializers.ModelSerializer):
    mondais = VocabMondaiSerializer(many=True, read_only=True)

    class Meta:
        model = VocabTest
        fields = ["id", "title", "mondais"]


# ================== 2. GRAMMAR (NGỮ PHÁP) ==================
class GrammarQuestionSerializer(serializers.ModelSerializer):
    class Meta:
        model = GrammarQuestion
        fields = "__all__"


class GrammarMondaiSerializer(serializers.ModelSerializer):
    questions = serializers.SerializerMethodField()

    class Meta:
        model = GrammarMondai
        fields = ["id", "mondai_number", "instruction", "passage", "questions"]

    def get_questions(self, obj):
        questions = obj.questions.all().order_by("order")
        return GrammarQuestionSerializer(questions, many=True).data


class GrammarTestSerializer(serializers.ModelSerializer):
    mondais = GrammarMondaiSerializer(many=True, read_only=True)

    class Meta:
        model = GrammarTest
        fields = ["id", "title", "mondais"]


# ================== 3. READING (ĐỌC HIỂU) ==================
class ReadingQuestionSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReadingQuestion
        fields = "__all__"


class ReadingMondaiSerializer(serializers.ModelSerializer):
    questions = serializers.SerializerMethodField()
    # Tạo trường ảo để trả về link ảnh
    passage_image_url = serializers.SerializerMethodField()

    class Meta:
        model = ReadingMondai
        fields = [
            "id",
            "mondai_number",
            "instruction",
            "passage",
            "passage_image_url",
            "questions",
        ]

    def get_questions(self, obj):
        questions = obj.questions.all().order_by("order")
        return ReadingQuestionSerializer(questions, many=True).data

    def get_passage_image_url(self, obj):
        if obj.passage_image:
            request = self.context.get("request")
            if request:
                return request.build_absolute_uri(obj.passage_image.url)
            return obj.passage_image.url
        return ""


class ReadingTestSerializer(serializers.ModelSerializer):
    mondais = ReadingMondaiSerializer(many=True, read_only=True)

    class Meta:
        model = ReadingTest
        fields = ["id", "title", "mondais"]


# ================== 4. LISTENING (NGHE HIỂU) ==================
class ListeningQuestionSerializer(serializers.ModelSerializer):
    audio_url = serializers.SerializerMethodField()
    image_url = serializers.SerializerMethodField()

    class Meta:
        model = ListeningQuestion
        fields = "__all__"

    def get_audio_url(self, obj):
        if obj.audio_file:
            request = self.context.get("request")
            if request:
                return request.build_absolute_uri(obj.audio_file.url)
            return obj.audio_file.url
        return ""

    def get_image_url(self, obj):
        if obj.image_file:
            request = self.context.get("request")
            if request:
                return request.build_absolute_uri(obj.image_file.url)
            return obj.image_file.url
        return ""


class ListeningMondaiSerializer(serializers.ModelSerializer):
    questions = serializers.SerializerMethodField()

    class Meta:
        model = ListeningMondai
        fields = ["id", "mondai_number", "instruction", "passage", "questions"]

    def get_questions(self, obj):
        questions = obj.questions.all().order_by("order")
        # Truyền context để hàm get_audio_url hoạt động
        return ListeningQuestionSerializer(
            questions, many=True, context=self.context
        ).data


class ListeningTestSerializer(serializers.ModelSerializer):
    mondais = ListeningMondaiSerializer(many=True, read_only=True)

    class Meta:
        model = ListeningTest
        fields = ["id", "title", "mondais"]


# ================== TRANSLATION (LUYỆN DỊCH) ==================


class TranslationEntrySerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source="user.username", read_only=True)

    class Meta:
        model = TranslationEntry
        fields = [
            "id",
            "user_name",
            "direction",
            "source_text",
            "user_translation",
            "correct_answer",
            "created_at",
        ]
        # Không cho phép user gửi id, nhưng các trường còn lại đều nhận được
        read_only_fields = ["id", "user_name", "created_at"]


# =======================================================


class FlashcardItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = FlashcardItem
        fields = "__all__"


class FlashcardListSerializer(serializers.ModelSerializer):
    items = FlashcardItemSerializer(many=True, read_only=True)
    user_name = serializers.CharField(source="user.username", read_only=True)
    ImageURL = serializers.CharField(read_only=True)  # <-- Thêm dòng này

    class Meta:
        model = FlashcardList
        fields = ["id", "title", "user_name", "created_at", "items", "ImageURL"]
