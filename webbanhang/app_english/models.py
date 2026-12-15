from django.db import models

# ================== TÀI LIỆU (MATERIAL) ==================


class MaterialCategory(models.Model):
    name = models.CharField(max_length=200, null=True, verbose_name="Tên danh mục")
    slug = models.SlugField(
        max_length=200, unique=True, verbose_name="Đường dẫn (VD: n1, n2)"
    )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = "Danh mục tài liệu"


class Material(models.Model):
    category = models.ForeignKey(
        MaterialCategory,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="materials",
        verbose_name="Danh mục",
    )
    title = models.CharField(max_length=200, verbose_name="Tên/Tiêu đề")
    description = models.TextField(null=True, blank=True, verbose_name="Mô tả")
    download_link = models.URLField(
        null=True, blank=True, verbose_name="Link tải xuống"
    )
    image = models.ImageField(
        upload_to="materials/", null=True, blank=True, verbose_name="Ảnh tài liệu"
    )

    def __str__(self):
        return self.title

    @property
    def ImageURL(self):
        try:
            url = self.image.url
        except:
            url = ""
        return url

    class Meta:
        verbose_name_plural = "Tài liệu"


# ================== 1. VOCAB (TỪ VỰNG) ==================


class VocabTest(models.Model):
    title = models.CharField(
        max_length=200, verbose_name="Tên bài test (VD: Đề thi tháng 12/2023)"
    )
    order = models.PositiveIntegerField(default=1, verbose_name="STT (Thứ tự bài test)")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ["order"]
        verbose_name_plural = "1. Vocab tests"


class VocabMondai(models.Model):
    test = models.ForeignKey(
        VocabTest,
        on_delete=models.CASCADE,
        related_name="mondais",
        verbose_name="Thuộc bài test",
    )
    order = models.PositiveIntegerField(default=1, verbose_name="STT (Thứ tự Mondai)")
    mondai_number = models.CharField(
        max_length=50, verbose_name="Số Mondai (VD: 問題1)"
    )
    # Thêm null=True, blank=True để không bắt buộc nhập
    instruction = models.TextField(null=True, blank=True, verbose_name="Yêu cầu đề bài")
    # THÊM TRƯỜNG NÀY VÀO (Có thể để trống)
    passage = models.TextField(null=True, blank=True, verbose_name="Đoạn văn (Nếu có)")

    def __str__(self):
        return f"{self.test.title} - {self.mondai_number}"

    class Meta:
        ordering = ["order"]
        verbose_name_plural = "1a. Vocab mondais"


class VocabQuestion(models.Model):
    mondai = models.ForeignKey(
        VocabMondai,
        on_delete=models.CASCADE,
        related_name="questions",
        verbose_name="Thuộc Mondai",
    )
    order = models.PositiveIntegerField(default=1, verbose_name="STT (Thứ tự hiển thị)")
    question_text = models.TextField(verbose_name="Nội dung câu hỏi")
    option_1 = models.CharField(max_length=200, verbose_name="Đáp án 1")
    option_2 = models.CharField(max_length=200, verbose_name="Đáp án 2")
    option_3 = models.CharField(max_length=200, verbose_name="Đáp án 3")
    option_4 = models.CharField(max_length=200, verbose_name="Đáp án 4")
    correct_answer = models.CharField(
        max_length=1,
        choices=[("1", "1"), ("2", "2"), ("3", "3"), ("4", "4")],
        verbose_name="Đáp án đúng",
    )
    explanation = models.TextField(null=True, blank=True, verbose_name="Giải thích")

    def __str__(self):
        return f"Câu {self.order} - {self.mondai.mondai_number}"

    class Meta:
        ordering = ["order"]
        verbose_name_plural = "1. Vocab questions"


# ================== 2. GRAMMAR (NGỮ PHÁP) ==================


class GrammarTest(models.Model):
    title = models.CharField(
        max_length=200, verbose_name="Tên bài test (VD: Đề thi tháng 12/2023)"
    )
    order = models.PositiveIntegerField(default=1, verbose_name="STT (Thứ tự bài test)")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ["order"]
        verbose_name_plural = "2. Grammar tests"


class GrammarMondai(models.Model):
    test = models.ForeignKey(
        GrammarTest,
        on_delete=models.CASCADE,
        related_name="mondais",
        verbose_name="Thuộc bài test",
    )
    order = models.PositiveIntegerField(default=1, verbose_name="STT (Thứ tự Mondai)")
    mondai_number = models.CharField(
        max_length=50, verbose_name="Số Mondai (VD: 問題1)"
    )
    # Thêm null=True, blank=True để không bắt buộc nhập
    instruction = models.TextField(null=True, blank=True, verbose_name="Yêu cầu đề bài")
    # THÊM TRƯỜNG NÀY VÀO
    passage = models.TextField(null=True, blank=True, verbose_name="Đoạn văn (Nếu có)")

    def __str__(self):
        return f"{self.test.title} - {self.mondai_number}"

    class Meta:
        ordering = ["order"]
        verbose_name_plural = "2a. Grammar mondais"


class GrammarQuestion(models.Model):
    mondai = models.ForeignKey(
        GrammarMondai,
        on_delete=models.CASCADE,
        related_name="questions",
        verbose_name="Thuộc Mondai",
    )
    order = models.PositiveIntegerField(default=1, verbose_name="STT (Thứ tự hiển thị)")
    question_text = models.TextField(verbose_name="Nội dung câu hỏi")
    option_1 = models.CharField(max_length=200, verbose_name="Đáp án 1")
    option_2 = models.CharField(max_length=200, verbose_name="Đáp án 2")
    option_3 = models.CharField(max_length=200, verbose_name="Đáp án 3")
    option_4 = models.CharField(max_length=200, verbose_name="Đáp án 4")
    correct_answer = models.CharField(
        max_length=1,
        choices=[("1", "1"), ("2", "2"), ("3", "3"), ("4", "4")],
        verbose_name="Đáp án đúng",
    )
    explanation = models.TextField(null=True, blank=True, verbose_name="Giải thích")

    def __str__(self):
        return f"Câu {self.order} - {self.mondai.mondai_number}"

    class Meta:
        ordering = ["order"]
        verbose_name_plural = "2. Grammar questions"


# ================== 3. READING (ĐỌC HIỂU) ==================


class ReadingTest(models.Model):
    title = models.CharField(
        max_length=200, verbose_name="Tên bài test (VD: Đề thi tháng 12/2023)"
    )
    order = models.PositiveIntegerField(default=1, verbose_name="STT (Thứ tự bài test)")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ["order"]
        verbose_name_plural = "3. Reading tests"


class ReadingMondai(models.Model):
    test = models.ForeignKey(
        ReadingTest,
        on_delete=models.CASCADE,
        related_name="mondais",
        verbose_name="Thuộc bài test",
    )
    order = models.PositiveIntegerField(default=1, verbose_name="STT (Thứ tự Mondai)")
    mondai_number = models.CharField(
        max_length=50, verbose_name="Số Mondai (VD: 問題1)"
    )
    # Thêm null=True, blank=True để không bắt buộc nhập
    instruction = models.TextField(null=True, blank=True, verbose_name="Yêu cầu đề bài")
    # THÊM TRƯỜNG NÀY VÀO
    passage = models.TextField(null=True, blank=True, verbose_name="Đoạn văn (Nếu có)")

    # THÊM TRƯỜNG NÀY VÀO ĐỂ TẢI ẢNH
    passage_image = models.ImageField(
        upload_to="reading/passages/",
        null=True,
        blank=True,
        verbose_name="Hoặc tải ảnh đoạn văn (Nếu có)",
    )

    def __str__(self):
        return f"{self.test.title} - {self.mondai_number}"

    class Meta:
        ordering = ["order"]
        verbose_name_plural = "3a. Reading mondais"


class ReadingQuestion(models.Model):
    mondai = models.ForeignKey(
        ReadingMondai,
        on_delete=models.CASCADE,
        related_name="questions",
        verbose_name="Thuộc Mondai",
    )
    order = models.PositiveIntegerField(default=1, verbose_name="STT (Thứ tự hiển thị)")
    question_text = models.TextField(verbose_name="Nội dung câu hỏi")
    option_1 = models.CharField(max_length=200, verbose_name="Đáp án 1")
    option_2 = models.CharField(max_length=200, verbose_name="Đáp án 2")
    option_3 = models.CharField(max_length=200, verbose_name="Đáp án 3")
    option_4 = models.CharField(max_length=200, verbose_name="Đáp án 4")
    correct_answer = models.CharField(
        max_length=1,
        choices=[("1", "1"), ("2", "2"), ("3", "3"), ("4", "4")],
        verbose_name="Đáp án đúng",
    )
    explanation = models.TextField(null=True, blank=True, verbose_name="Giải thích")

    def __str__(self):
        return f"Câu {self.order} - {self.mondai.mondai_number}"

    class Meta:
        ordering = ["order"]
        verbose_name_plural = "3. Reading questions"


# ================== 4. LISTENING (NGHE HIỂU) ==================


class ListeningTest(models.Model):
    title = models.CharField(
        max_length=200, verbose_name="Tên bài test (VD: Đề thi tháng 12/2023)"
    )
    order = models.PositiveIntegerField(default=1, verbose_name="STT (Thứ tự bài test)")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ["order"]
        verbose_name_plural = "4. Listening tests"


class ListeningMondai(models.Model):
    test = models.ForeignKey(
        ListeningTest,
        on_delete=models.CASCADE,
        related_name="mondais",
        verbose_name="Thuộc bài test",
    )
    order = models.PositiveIntegerField(default=1, verbose_name="STT (Thứ tự Mondai)")
    mondai_number = models.CharField(
        max_length=50, verbose_name="Số Mondai (VD: 問題1)"
    )
    instruction = models.TextField(verbose_name="Yêu cầu đề bài")

    def __str__(self):
        return f"{self.test.title} - {self.mondai_number}"

    class Meta:
        ordering = ["order"]
        verbose_name_plural = "4a. Listening mondais"


class ListeningQuestion(models.Model):
    mondai = models.ForeignKey(
        ListeningMondai,
        on_delete=models.CASCADE,
        related_name="questions",
        verbose_name="Thuộc Mondai",
    )
    order = models.PositiveIntegerField(default=1, verbose_name="STT (Thứ tự hiển thị)")
    question_text = models.TextField(verbose_name="Nội dung câu hỏi")

    audio_file = models.FileField(
        upload_to="listening/audio/", verbose_name="File Audio", null=True, blank=True
    )
    image_file = models.ImageField(
        upload_to="listening/images/",
        verbose_name="File Ảnh (có thể bỏ trống)",
        null=True,
        blank=True,
    )

    option_1 = models.CharField(max_length=200, verbose_name="Đáp án 1")
    option_2 = models.CharField(max_length=200, verbose_name="Đáp án 2")
    option_3 = models.CharField(max_length=200, verbose_name="Đáp án 3")
    option_4 = models.CharField(max_length=200, verbose_name="Đáp án 4")
    correct_answer = models.CharField(
        max_length=1,
        choices=[("1", "1"), ("2", "2"), ("3", "3"), ("4", "4")],
        verbose_name="Đáp án đúng",
    )
    transcript = models.TextField(
        null=True, blank=True, verbose_name="Transcript (Lời thoại/Giải thích)"
    )

    def __str__(self):
        return f"Câu {self.order} - {self.mondai.mondai_number}"

    class Meta:
        ordering = ["order"]
        verbose_name_plural = "4. Listening questions"


# ================== TRANSLATION (LUYỆN DỊCH) ==================


class TranslationEntry(models.Model):
    # Lưu thông tin người dùng (sử dụng CustomUser của Django)
    user = models.ForeignKey(
        "auth.User",
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        verbose_name="Người tạo",
    )
    created_at = models.DateTimeField(auto_now_add=True)

    # Hướng dịch (V->J hoặc J->V)
    DIRECTION_CHOICES = [
        ("VJ", "Việt sang Nhật"),
        ("JV", "Nhật sang Việt"),
    ]
    direction = models.CharField(
        max_length=2, choices=DIRECTION_CHOICES, default="VJ", verbose_name="Hướng dịch"
    )

    # Nội dung
    source_text = models.TextField(verbose_name="Câu đề bài (Nguồn)")
    user_translation = models.TextField(
        blank=True, null=True, verbose_name="Bản dịch của bạn"
    )  # Ban đầu có thể để trống
    correct_answer = models.TextField(verbose_name="Đáp án chuẩn")

    def __str__(self):
        return f"[{self.direction}] {self.source_text[:30]}..."

    class Meta:
        verbose_name_plural = "Bài dịch (Luyện dịch)"
        ordering = ["-created_at"]


# ====================================================================


class Flashcard(models.Model):
    word = models.CharField(max_length=100, verbose_name="Từ tiếng Nhật (VD: 学校)")
    reading = models.CharField(
        max_length=100, blank=True, null=True, verbose_name="Phiên âm (VD: がっこう)"
    )
    meaning = models.CharField(
        max_length=200, verbose_name="Nghĩa tiếng Việt (VD: trường học)"
    )

    # Phân loại thẻ (VD: N5, Bài 1...)
    level = models.CharField(max_length=50, default="N5", verbose_name="Cấp độ/Bài")

    def __str__(self):
        return f"{self.word} - {self.meaning}"


# ================== FLASHCARD (THẺ GHI NHỚ) ==================
# ================== FLASHCARD (THẺ GHI NHỚ) ==================


class FlashcardList(models.Model):
    user = models.ForeignKey(
        "auth.User",
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        verbose_name="Người tạo",
    )
    title = models.CharField(max_length=200, verbose_name="Tên bộ thẻ")
    image = models.ImageField(
        upload_to="flashcard_covers/",
        null=True,
        blank=True,
        verbose_name="Ảnh đại diện bộ thẻ",
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name_plural = "Bộ thẻ Flashcard"
        ordering = ["-created_at"]

    @property
    def ImageURL(self):
        try:
            return self.image.url
        except:
            return ""


class FlashcardItem(models.Model):
    flashcard_list = models.ForeignKey(
        FlashcardList,
        on_delete=models.CASCADE,
        related_name="items",
        verbose_name="Thuộc bộ thẻ",
    )
    word = models.CharField(max_length=100, verbose_name="Từ tiếng Nhật")
    reading = models.CharField(
        max_length=100, blank=True, null=True, verbose_name="Phiên âm"
    )
    meaning = models.CharField(max_length=200, verbose_name="Nghĩa tiếng Việt")
    usage = models.TextField(blank=True, null=True, verbose_name="Cách dùng")
    example = models.TextField(blank=True, null=True, verbose_name="Ví dụ")

    def __str__(self):
        return f"{self.word} - {self.meaning}"

    class Meta:
        verbose_name_plural = "Thẻ trong bộ"
