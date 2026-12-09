from rest_framework import serializers

from content.api.staff.serializers.mixins import ClearUploadedImagesMixin, SanitizeHtmlMixin
from content.models import AboutPage, Facility, Leader


class StaffAboutPageSerializer(SanitizeHtmlMixin, serializers.ModelSerializer):
    html_fields = (
        "introduction_en",
        "introduction_bn",
        "introduction_ar",
        "vision_en",
        "vision_bn",
        "vision_ar",
        "mission_en",
        "mission_bn",
        "mission_ar",
        "history_en",
        "history_bn",
        "history_ar",
        "quranic_approach_en",
        "quranic_approach_bn",
        "quranic_approach_ar",
        "principal_message_en",
        "principal_message_bn",
        "principal_message_ar",
    )
    class Meta:
        model = AboutPage
        fields = [
            "id",
            "introduction_en",
            "introduction_bn",
            "introduction_ar",
            "vision_en",
            "vision_bn",
            "vision_ar",
            "mission_en",
            "mission_bn",
            "mission_ar",
            "history_en",
            "history_bn",
            "history_ar",
            "quranic_approach_en",
            "quranic_approach_bn",
            "quranic_approach_ar",
            "principal_message_en",
            "principal_message_bn",
            "principal_message_ar",
        ]


class StaffLeaderSerializer(SanitizeHtmlMixin, ClearUploadedImagesMixin, serializers.ModelSerializer):
    html_fields = ("bio_en", "bio_bn", "bio_ar")
    uploaded_image_fields = ("photo",)
    clear_photo = serializers.BooleanField(required=False, write_only=True)

    class Meta:
        model = Leader
        fields = [
            "id",
            "name_en",
            "name_bn",
            "name_ar",
            "role_en",
            "role_bn",
            "role_ar",
            "bio_en",
            "bio_bn",
            "bio_ar",
            "photo",
            "clear_photo",
            "photo_url",
            "panel",
            "order",
        ]


class StaffFacilitySerializer(SanitizeHtmlMixin, ClearUploadedImagesMixin, serializers.ModelSerializer):
    html_fields = ("description_en", "description_bn", "description_ar")
    uploaded_image_fields = ("image",)
    clear_image = serializers.BooleanField(required=False, write_only=True)

    class Meta:
        model = Facility
        fields = [
            "id",
            "title_en",
            "title_bn",
            "title_ar",
            "description_en",
            "description_bn",
            "description_ar",
            "image",
            "clear_image",
            "image_url",
            "order",
        ]
