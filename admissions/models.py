from django.db import models, transaction
from django.utils import timezone


class Gender(models.TextChoices):
    MALE = "male", "Male"
    FEMALE = "female", "Female"


class ApplicationStatus(models.TextChoices):
    PENDING = "pending", "Pending Verification"
    APPROVED = "approved", "Approved"
    REJECTED = "rejected", "Rejected"


class PaymentMethodCode(models.TextChoices):
    BKASH = "bkash", "bKash"
    NAGAD = "nagad", "Nagad"
    ROCKET = "rocket", "Rocket"
    BANK = "bank", "Bank Transfer"


class AdmissionFee(models.Model):
    grade = models.ForeignKey(
        "content.CurriculumGrade",
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="admission_fees",
        help_text="Leave empty for the default fee shown to all applicants.",
    )
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    currency = models.CharField(max_length=8, default="BDT")
    label_en = models.CharField(max_length=120, default="Admission Fee")
    label_bn = models.CharField(max_length=120, default="ভর্তি ফি")
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["grade__order", "id"]

    def __str__(self) -> str:
        target = self.grade.name_en if self.grade else "Default"
        return f"{target}: {self.currency} {self.amount}"

    def display_amount(self) -> str:
        return f"{self.currency} {int(self.amount):,}"


class FeeTrack(models.TextChoices):
    BANGLA = "bangla", "Bangla version"
    ENGLISH = "english", "English version"


class FeeScheduleRow(models.Model):
    """Published class fees: one-time admission, annual session, monthly tuition."""

    track = models.CharField(max_length=20, choices=FeeTrack.choices)
    name_en = models.CharField(max_length=80)
    name_bn = models.CharField(max_length=80)
    admission_fee = models.PositiveIntegerField()
    session_fee = models.PositiveIntegerField()
    monthly_fee = models.PositiveIntegerField()
    hifz_fee = models.PositiveIntegerField(null=True, blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["track", "order", "id"]

    def __str__(self) -> str:
        return f"{self.track}: {self.name_en}"


class PaymentMethod(models.Model):
    code = models.SlugField(max_length=20, unique=True)
    name_en = models.CharField(max_length=80)
    name_bn = models.CharField(max_length=80)
    account_number = models.CharField(max_length=80, blank=True, default="")
    account_name = models.CharField(max_length=120, blank=True)
    bank_name = models.CharField(max_length=120, blank=True)
    payment_type_en = models.CharField(max_length=80, blank=True, default="")
    payment_type_bn = models.CharField(max_length=80, blank=True, default="")
    instructions_en = models.TextField(blank=True, default="")
    instructions_bn = models.TextField(blank=True, default="")
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self) -> str:
        return self.name_en

    def localized(self, field: str, lang: str) -> str:
        lang = "bn" if lang == "bn" else "en"
        value = getattr(self, f"{field}_{lang}", "") or ""
        if value:
            return value
        fallback = "en" if lang == "bn" else "bn"
        return getattr(self, f"{field}_{fallback}", "") or ""


class PaymentDetail(models.Model):
    method = models.ForeignKey(
        PaymentMethod, on_delete=models.CASCADE, related_name="details"
    )
    label_en = models.CharField(max_length=120, blank=True)
    label_bn = models.CharField(max_length=120, blank=True)
    value_en = models.TextField(blank=True)
    value_bn = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self) -> str:
        return self.label_en or self.label_bn or f"Detail {self.pk}"


class AdmissionApplication(models.Model):
    application_id = models.CharField(max_length=32, unique=True, editable=False)
    student_name = models.CharField(max_length=150)
    student_name_bn = models.CharField(max_length=150)
    date_of_birth = models.DateField()
    gender = models.CharField(max_length=10, choices=Gender.choices)
    birth_certificate = models.FileField(upload_to="admissions/birth-certificates/")
    previous_class = models.CharField(max_length=80, blank=True)
    applying_class = models.CharField(max_length=80)
    student_photo = models.ImageField(upload_to="admissions/photos/")
    guardian_nid = models.FileField(upload_to="admissions/guardian-nids/", blank=True)
    guardian_photo = models.ImageField(upload_to="admissions/guardian-photos/", blank=True)
    academic_documents = models.FileField(
        upload_to="admissions/academic-documents/", blank=True
    )
    student_address = models.TextField()
    father_name = models.CharField(max_length=150)
    mother_name = models.CharField(max_length=150)
    guardian_name = models.CharField(max_length=150)
    father_occupation = models.CharField(max_length=120)
    mother_occupation = models.CharField(max_length=120, blank=True)
    mobile = models.CharField(max_length=20)
    email = models.EmailField()
    guardian_address = models.TextField()
    emergency_contact = models.CharField(max_length=80)
    previous_academic_info = models.TextField(blank=True)
    special_requirements = models.TextField(blank=True)
    status = models.CharField(
        max_length=20,
        choices=ApplicationStatus.choices,
        default=ApplicationStatus.PENDING,
    )
    payment_method = models.CharField(max_length=20, default="")
    transaction_id = models.CharField(max_length=80, default="")
    payment_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    payment_date = models.DateField(default=timezone.localdate)
    payer_mobile = models.CharField(max_length=20, default="")
    payment_screenshot = models.ImageField(
        upload_to="admissions/payments/", blank=True
    )
    receipt_id = models.CharField(max_length=32, unique=True, editable=False)
    receipt_pdf = models.FileField(upload_to="admissions/receipts/", blank=True)
    receipt_email_sent = models.BooleanField(default=False)
    rejection_reason = models.TextField(blank=True)
    reviewed_at = models.DateTimeField(null=True, blank=True)
    reviewed_by = models.ForeignKey(
        "auth.User",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="reviewed_applications",
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["mobile", "date_of_birth"], name="application_phone_dob"),
            models.Index(fields=["status", "-created_at"], name="application_status_created"),
        ]
        constraints = [
            models.UniqueConstraint(
                fields=["transaction_id"],
                condition=~models.Q(transaction_id=""),
                name="unique_admission_transaction_id",
            )
        ]

    def __str__(self) -> str:
        return f"{self.application_id} — {self.student_name}"

    def payment_method_label(self) -> str:
        method = PaymentMethod.objects.filter(code=self.payment_method).first()
        if method:
            return method.name_en
        return self.payment_method

    def transaction_data(self) -> dict:
        screenshot = self.payment_screenshot.url if self.payment_screenshot else ""
        return {
            "payment_method": self.payment_method,
            "transaction_id": self.transaction_id,
            "payment_amount": str(self.payment_amount),
            "payment_date": self.payment_date.isoformat() if self.payment_date else "",
            "payer_mobile": self.payer_mobile,
            "payment_screenshot": screenshot,
        }

    def save(self, *args, **kwargs):
        if not self.application_id:
            with transaction.atomic():
                self.application_id, generated_receipt = self._next_ids()
                if not self.receipt_id:
                    self.receipt_id = generated_receipt
                super().save(*args, **kwargs)
            return
        if not self.receipt_id:
            self.receipt_id = self._receipt_id_for(self.application_id)
        super().save(*args, **kwargs)

    @classmethod
    def _next_ids(cls) -> tuple[str, str]:
        # select_for_update() locks the existing rows for this transaction so
        # two submissions can't read the same highest number.
        highest = 0
        rows = cls.objects.select_for_update().values_list("application_id", "receipt_id")
        for application_id, receipt_id in rows:
            highest = max(highest, cls._number_in(application_id), cls._number_in(receipt_id))
        number = highest + 1
        while cls.objects.filter(application_id=str(number)).exists():
            number += 1
        return str(number), cls._unique_receipt_id(number)

    @staticmethod
    def _number_in(raw: str) -> int:
        text = (raw or "").strip()
        if text.isdigit():
            return int(text)
        tail = text.rsplit("-", 1)[-1]
        if tail.isdigit():
            return int(tail)
        return 0

    @classmethod
    def _receipt_id_for(cls, application_id: str) -> str:
        number = cls._number_in(application_id) or cls.objects.count() + 1
        return cls._unique_receipt_id(number)

    @classmethod
    def _unique_receipt_id(cls, number: int) -> str:
        candidate = str(number)
        while cls.objects.filter(receipt_id=candidate).exists():
            number += 1
            candidate = str(number)
        return candidate

