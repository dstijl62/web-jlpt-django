from django.contrib import admin
from .models import (
    MaterialCategory,
    Material,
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
)


# ================== 1. TÀI LIỆU (MATERIAL) ==================
@admin.register(MaterialCategory)
class MaterialCategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "slug")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Material)
class MaterialAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "category", "download_link")
    list_filter = ("category",)
    search_fields = ("title", "description")


# ================== 2. VOCAB (TỪ VỰNG) ==================
class VocabQuestionInline(admin.StackedInline):
    model = VocabQuestion
    extra = 1
    fields = (
        "order",
        "question_text",
        "option_1",
        "option_2",
        "option_3",
        "option_4",
        "correct_answer",
        "explanation",
    )


class VocabMondaiInline(admin.StackedInline):
    model = VocabMondai
    extra = 1


@admin.register(VocabTest)
class VocabTestAdmin(admin.ModelAdmin):
    list_display = ("id", "order", "title", "created_at")
    list_editable = ("order",)
    list_filter = ("order",)
    search_fields = ("title",)
    ordering = ("order",)
    inlines = [VocabMondaiInline]


@admin.register(VocabMondai)
class VocabMondaiAdmin(admin.ModelAdmin):
    list_display = ("id", "order", "mondai_number", "test", "get_question_count")
    list_editable = ("order",)
    list_filter = ("test", "order", "mondai_number")
    search_fields = ("mondai_number",)
    inlines = [VocabQuestionInline]
    raw_id_fields = ("test",)
    ordering = ("order",)

    def get_question_count(self, obj):
        return obj.questions.count()

    get_question_count.short_description = "Số câu hỏi"


# ================== 3. GRAMMAR (NGỮ PHÁP) ==================
class GrammarQuestionInline(admin.StackedInline):
    model = GrammarQuestion
    extra = 1
    fields = (
        "order",
        "question_text",
        "option_1",
        "option_2",
        "option_3",
        "option_4",
        "correct_answer",
        "explanation",
    )


class GrammarMondaiInline(admin.StackedInline):
    model = GrammarMondai
    extra = 1


@admin.register(GrammarTest)
class GrammarTestAdmin(admin.ModelAdmin):
    list_display = ("id", "order", "title", "created_at")
    list_editable = ("order",)
    list_filter = ("order",)
    search_fields = ("title",)
    ordering = ("order",)
    inlines = [GrammarMondaiInline]


@admin.register(GrammarMondai)
class GrammarMondaiAdmin(admin.ModelAdmin):
    list_display = ("id", "order", "mondai_number", "test", "get_question_count")
    list_editable = ("order",)
    list_filter = ("test", "order", "mondai_number")
    search_fields = ("mondai_number",)
    inlines = [GrammarQuestionInline]
    raw_id_fields = ("test",)
    ordering = ("order",)

    def get_question_count(self, obj):
        return obj.questions.count()

    get_question_count.short_description = "Số câu hỏi"


# ================== 4. READING (ĐỌC HIỂU) ==================
class ReadingQuestionInline(admin.StackedInline):
    model = ReadingQuestion
    extra = 1
    fields = (
        "order",
        "question_text",
        "option_1",
        "option_2",
        "option_3",
        "option_4",
        "correct_answer",
        "explanation",
    )


class ReadingMondaiInline(admin.StackedInline):
    model = ReadingMondai
    extra = 1
    fields = (
        "order",
        "mondai_number",
        "instruction",
        "passage",
        "passage_image",
    )  # <-- Thêm passage_image vào đây


@admin.register(ReadingTest)
class ReadingTestAdmin(admin.ModelAdmin):
    list_display = ("id", "order", "title", "created_at")
    list_editable = ("order",)
    list_filter = ("order",)
    search_fields = ("title",)
    ordering = ("order",)
    inlines = [ReadingMondaiInline]


@admin.register(ReadingMondai)
class ReadingMondaiAdmin(admin.ModelAdmin):
    list_display = ("id", "order", "mondai_number", "test", "get_question_count")
    list_editable = ("order",)
    list_filter = ("test", "order", "mondai_number")
    search_fields = ("mondai_number",)
    inlines = [ReadingQuestionInline]
    raw_id_fields = ("test",)
    ordering = ("order",)

    def get_question_count(self, obj):
        return obj.questions.count()

    get_question_count.short_description = "Số câu hỏi"


# ================== 5. LISTENING (NGHE HIỂU) ==================
class ListeningQuestionInline(admin.StackedInline):
    model = ListeningQuestion
    extra = 1
    fields = (
        "order",
        "question_text",
        "audio_file",
        "image_file",
        "option_1",
        "option_2",
        "option_3",
        "option_4",
        "correct_answer",
        "transcript",
    )


class ListeningMondaiInline(admin.StackedInline):
    model = ListeningMondai
    extra = 1


@admin.register(ListeningTest)
class ListeningTestAdmin(admin.ModelAdmin):
    list_display = ("id", "order", "title", "created_at")
    list_editable = ("order",)
    list_filter = ("order",)
    search_fields = ("title",)
    ordering = ("order",)
    inlines = [ListeningMondaiInline]


@admin.register(ListeningMondai)
class ListeningMondaiAdmin(admin.ModelAdmin):
    list_display = ("id", "order", "mondai_number", "test", "get_question_count")
    list_editable = ("order",)
    list_filter = ("test", "order", "mondai_number")
    search_fields = ("mondai_number",)
    inlines = [ListeningQuestionInline]
    raw_id_fields = ("test",)
    ordering = ("order",)

    def get_question_count(self, obj):
        return obj.questions.count()

    get_question_count.short_description = "Số câu hỏi"
