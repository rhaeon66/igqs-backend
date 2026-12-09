from decimal import Decimal, InvalidOperation

from rest_framework import serializers

from admissions.eligibility import expected_fee_amount, resolve_admission_grade
from admissions.models import (
    AdmissionApplication,
    AdmissionFee,
    FeeScheduleRow,
    Gender,
    PaymentMethod,
)

# Magic-byte signatures for the file types we accept as a birth certificate.
# Checked against real file content, not just the extension or the
# client-supplied content-type header.
_PDF_SIGNATURE = b"%PDF-"
_JPEG_SIGNATURE = b"\xff\xd8\xff"
_PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
_MAX_DOCUMENT_BYTES = 6 * 1024 * 1024


def _accepted_document(value, *, missing: str, invalid: str):
    if not value:
        raise serializers.ValidationError(missing)
    if value.size > _MAX_DOCUMENT_BYTES:
        raise serializers.ValidationError("The file is too large.")
    head = value.read(8)
    value.seek(0)
    if not (
        head.startswith(_PDF_SIGNATURE)
        or head.startswith(_JPEG_SIGNATURE)
        or head.startswith(_PNG_SIGNATURE)
    ):
        raise serializers.ValidationError(invalid)
    return value


def lang_of(request) -> str:
    # Admission records are Bangla and English. Arabic uses the English copy.
    if request and request.query_params.get("lang") in ("en", "ar"):
        return "en"
    return "bn"


class AdmissionFeeSerializer(serializers.ModelSerializer):
    grade_slug = serializers.SerializerMethodField()
    grade_name = serializers.SerializerMethodField()
    label = serializers.SerializerMethodField()
    display = serializers.SerializerMethodField()

    class Meta:
        model = AdmissionFee
        fields = [
            "grade_slug",
            "grade_name",
            "amount",
            "currency",
            "label",
            "display",
        ]

    def get_grade_slug(self, obj):
        return obj.grade.slug if obj.grade else None

    def get_grade_name(self, obj):
        lang = lang_of(self.context.get("request"))
        if not obj.grade:
            return None
        return obj.grade.localized("name", lang)

    def get_label(self, obj):
        lang = lang_of(self.context.get("request"))
        return obj.label_bn if lang == "bn" and obj.label_bn else obj.label_en

    def get_display(self, obj):
        return obj.display_amount()


class FeeScheduleRowSerializer(serializers.ModelSerializer):
    name = serializers.SerializerMethodField()

    class Meta:
        model = FeeScheduleRow
        fields = ["name", "admission", "session", "monthly", "hifz"]

    admission = serializers.IntegerField(source="admission_fee")
    session = serializers.IntegerField(source="session_fee")
    monthly = serializers.IntegerField(source="monthly_fee")
    hifz = serializers.IntegerField(source="hifz_fee", allow_null=True)

    def get_name(self, obj):
        lang = "en" if (self.context.get("request") and self.context["request"].query_params.get("lang") in ("en", "ar")) else "bn"
        if lang == "bn" and obj.name_bn:
            return obj.name_bn
        return obj.name_en


class PaymentMethodSerializer(serializers.ModelSerializer):
    name = serializers.SerializerMethodField()
    details = serializers.SerializerMethodField()

    class Meta:
        model = PaymentMethod
        fields = ["code", "name", "details"]

    def get_name(self, obj):
        return obj.localized("name", lang_of(self.context.get("request")))

    def get_details(self, obj):
        lang = lang_of(self.context.get("request"))
        rows = []
        for detail in obj.details.all():
            label = detail.label_bn if lang == "bn" else detail.label_en
            value = detail.value_bn if lang == "bn" else detail.value_en
            label = label or (detail.label_en if lang == "bn" else detail.label_bn)
            value = value or (detail.value_en if lang == "bn" else detail.value_bn)
            if label or value:
                rows.append({"label": label, "value": value})
        if rows:
            return rows
        labels = (
            {
                "account_name": "হিসাবের নাম",
                "account_number": "হিসাব নম্বর",
                "bank_name": "ব্যাংক",
                "payment_type": "পেমেন্টের ধরন",
            }
            if lang == "bn"
            else {
                "account_name": "Account name",
                "account_number": "Account number",
                "bank_name": "Bank",
                "payment_type": "Payment type",
            }
        )
        for field in ("account_name", "account_number", "bank_name"):
            value = (getattr(obj, field, "") or "").strip()
            if value:
                rows.append({"label": labels[field], "value": value})
        payment_type = obj.localized("payment_type", lang).strip()
        if payment_type:
            rows.append({"label": labels["payment_type"], "value": payment_type})
        instructions = obj.localized("instructions", lang).strip()
        if instructions:
            rows.append({"label": "", "value": instructions})
        return rows


class AdmissionApplicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = AdmissionApplication
        fields = [
            "application_id",
            "student_name",
            "student_name_bn",
            "date_of_birth",
            "gender",
            "birth_certificate",
            "previous_class",
            "applying_class",
            "student_photo",
            "guardian_nid",
            "guardian_photo",
            "academic_documents",
            "student_address",
            "father_name",
            "mother_name",
            "guardian_name",
            "father_occupation",
            "mother_occupation",
            "mobile",
            "email",
            "guardian_address",
            "emergency_contact",
            "previous_academic_info",
            "special_requirements",
            "payment_method",
            "transaction_id",
            "payment_amount",
            "payment_date",
            "payer_mobile",
            "payment_screenshot",
            "status",
            "created_at",
            "receipt_id",
        ]
        read_only_fields = ["application_id", "receipt_id", "status", "created_at"]
        extra_kwargs = {
            "guardian_nid": {"required": True},
            "guardian_photo": {"required": True},
            "academic_documents": {"required": False},
        }

    def validate_gender(self, value):
        if value not in Gender.values:
            raise serializers.ValidationError("Invalid gender.")
        return value

    def validate_birth_certificate(self, value):
        return _accepted_document(
            value,
            missing="Upload the birth certificate.",
            invalid="Upload the birth certificate as a PDF, JPEG, or PNG file.",
        )

    def validate_guardian_nid(self, value):
        return _accepted_document(
            value,
            missing="Upload the guardian's national ID.",
            invalid="Upload the national ID as a PDF, JPEG, or PNG file.",
        )

    def validate_academic_documents(self, value):
        if not value:
            return value
        return _accepted_document(
            value,
            missing="",
            invalid="Upload the marksheet and TC as a PDF, JPEG, or PNG file.",
        )

    def validate_payment_method(self, value):
        if not PaymentMethod.objects.filter(code=value, is_active=True).exists():
            raise serializers.ValidationError("This payment method is not available.")
        return value

    def validate_payment_screenshot(self, value):
        if not value:
            raise serializers.ValidationError("Upload a payment screenshot.")
        return value

    def validate_transaction_id(self, value):
        trx = (value or "").strip()
        if len(trx) < 4:
            raise serializers.ValidationError("Enter a valid transaction ID.")
        qs = AdmissionApplication.objects.filter(transaction_id__iexact=trx)
        if self.instance:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise serializers.ValidationError("This transaction ID is already linked to an application.")
        return trx

    def validate_payment_amount(self, value):
        try:
            amount = Decimal(value)
        except (InvalidOperation, TypeError):
            raise serializers.ValidationError("Enter a valid payment amount.")
        if amount <= 0:
            raise serializers.ValidationError("Payment amount must be greater than zero.")
        return amount

    def validate_payer_mobile(self, value):
        mobile = (value or "").strip()
        if len(mobile) < 8:
            raise serializers.ValidationError("Enter the payer's mobile number.")
        return mobile

    def validate_payment_date(self, value):
        if not value:
            raise serializers.ValidationError("Enter the payment date.")
        return value

    def validate(self, attrs):
        if not attrs.get("payment_screenshot"):
            raise serializers.ValidationError(
                {"payment_screenshot": "Upload a payment screenshot."}
            )
        slug = (self.initial_data.get("applying_class_slug") or "").strip()
        grade = resolve_admission_grade(slug=slug, name=attrs.get("applying_class") or "")
        if not grade:
            raise serializers.ValidationError(
                {
                    "applying_class": "Choose a class that is open for admission."
                }
            )
        expected = expected_fee_amount(grade)
        if expected is None:
            raise serializers.ValidationError(
                {"payment_amount": "Admission fee is not configured."}
            )
        submitted = attrs.get("payment_amount")
        if submitted is not None and Decimal(submitted) != expected:
            raise serializers.ValidationError(
                {
                    "payment_amount": f"Payment amount must be {expected}."
                }
            )
        attrs["payment_amount"] = expected
        attrs["_grade"] = grade
        return attrs

    def create(self, validated_data):
        validated_data.pop("_grade", None)
        return super().create(validated_data)
