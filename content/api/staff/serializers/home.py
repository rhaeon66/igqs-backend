from rest_framework import serializers

from content.api.public.serializers import abs_url
from content.api.staff.serializers.mixins import ClearUploadedImagesMixin, SanitizeHtmlMixin
from content.api.public.serializers import media_or_static
from content.models import (
    HeroSlide,
    HomeContent,
    HomeSection,
    HomeStat,
    PageBlock,
    SectionImage,
    SiteSettings,
    Testimonial,
    WhyChooseItem,
)


class StaffSiteSettingsSerializer(ClearUploadedImagesMixin, serializers.ModelSerializer):
    uploaded_image_fields = ("logo",)
    logo_src = serializers.SerializerMethodField()
    clear_logo = serializers.BooleanField(required=False, write_only=True)

    class Meta:
        model = SiteSettings
        fields = [
            "id",
            "school_name_en",
            "school_name_bn",
            "tagline_en",
            "tagline_bn",
            "logo",
            "clear_logo",
            "logo_url",
            "logo_src",
            "address_en",
            "address_bn",
            "phone_primary",
            "phone_secondary",
            "email",
            "map_embed_url",
            "office_hours_en",
            "office_hours_bn",
            "facebook_url",
            "youtube_url",
            "instagram_url",
            "whatsapp_url",
            "admission_open",
            "admission_announcement_en",
            "admission_announcement_bn",
            "admission_announcement_ar",
        ]

    def get_logo_src(self, obj):
        return abs_url(self.context.get("request"), obj.logo_src)


class StaffHomeContentSerializer(SanitizeHtmlMixin, ClearUploadedImagesMixin, serializers.ModelSerializer):
    uploaded_image_fields = ("hero_image", "principal_photo", "chairman_photo")
    html_fields = (
        "welcome_en",
        "welcome_bn",
        "welcome_ar",
        "about_preview_en",
        "about_preview_bn",
        "about_preview_ar",
        "principal_message_en",
        "principal_message_bn",
        "principal_message_ar",
        "chairman_message_en",
        "chairman_message_bn",
        "chairman_message_ar",
        "goals_en",
        "goals_bn",
        "goals_ar",
        "beacon_en",
        "beacon_bn",
        "beacon_ar",
        "dreams_en",
        "dreams_bn",
        "dreams_ar",
        "child_gain_en",
        "child_gain_bn",
        "child_gain_ar",
        "holistic_en",
        "holistic_bn",
        "holistic_ar",
        "admission_procedures_en",
        "admission_procedures_bn",
        "admission_procedures_ar",
        "tuition_en",
        "tuition_bn",
        "tuition_ar",
        "uniform_en",
        "uniform_bn",
        "uniform_ar",
        "portal_en",
        "portal_bn",
        "portal_ar",
        "fee_pay_en",
        "fee_pay_bn",
        "fee_pay_ar",
    )
    clear_hero_image = serializers.BooleanField(required=False, write_only=True)
    clear_principal_photo = serializers.BooleanField(required=False, write_only=True)
    clear_chairman_photo = serializers.BooleanField(required=False, write_only=True)

    class Meta:
        model = HomeContent
        fields = [
            "id",
            "hero_title_en",
            "hero_title_bn",
            "hero_title_ar",
            "hero_subtitle_en",
            "hero_subtitle_bn",
            "hero_subtitle_ar",
            "hero_image",
            "clear_hero_image",
            "hero_image_url",
            "welcome_en",
            "welcome_bn",
            "welcome_ar",
            "about_preview_en",
            "about_preview_bn",
            "about_preview_ar",
            "principal_name_en",
            "principal_name_bn",
            "principal_name_ar",
            "principal_title_en",
            "principal_title_bn",
            "principal_title_ar",
            "principal_message_en",
            "principal_message_bn",
            "principal_message_ar",
            "principal_photo",
            "clear_principal_photo",
            "principal_photo_url",
            "chairman_name_en",
            "chairman_name_bn",
            "chairman_name_ar",
            "chairman_title_en",
            "chairman_title_bn",
            "chairman_title_ar",
            "chairman_message_en",
            "chairman_message_bn",
            "chairman_message_ar",
            "chairman_photo",
            "clear_chairman_photo",
            "chairman_photo_url",
            "goals_en",
            "goals_bn",
            "goals_ar",
            "beacon_en",
            "beacon_bn",
            "beacon_ar",
            "dreams_en",
            "dreams_bn",
            "dreams_ar",
            "child_gain_en",
            "child_gain_bn",
            "child_gain_ar",
            "holistic_en",
            "holistic_bn",
            "holistic_ar",
            "admission_procedures_en",
            "admission_procedures_bn",
            "admission_procedures_ar",
            "tuition_en",
            "tuition_bn",
            "tuition_ar",
            "uniform_en",
            "uniform_bn",
            "uniform_ar",
            "portal_en",
            "portal_bn",
            "portal_ar",
            "fee_pay_en",
            "fee_pay_bn",
            "fee_pay_ar",
        ]


class StaffHomeSectionSerializer(SanitizeHtmlMixin, ClearUploadedImagesMixin, serializers.ModelSerializer):
    html_fields = ("description_en", "description_bn", "description_ar")
    uploaded_image_fields = ("image",)
    clear_image = serializers.BooleanField(required=False, write_only=True)
    image_src = serializers.SerializerMethodField()

    class Meta:
        model = HomeSection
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
            "image_src",
            "order",
        ]

    def get_image_src(self, obj):
        return media_or_static(self.context.get("request"), obj.image_src)


class StaffSectionImageSerializer(ClearUploadedImagesMixin, serializers.ModelSerializer):
    uploaded_image_fields = ("image",)
    clear_image = serializers.BooleanField(required=False, write_only=True)
    image_src = serializers.SerializerMethodField()

    class Meta:
        model = SectionImage
        fields = ["id", "page", "key", "image", "clear_image", "image_url", "image_src"]

    def get_image_src(self, obj):
        return media_or_static(self.context.get("request"), obj.image_src)


class StaffPageBlockSerializer(SanitizeHtmlMixin, ClearUploadedImagesMixin, serializers.ModelSerializer):
    html_fields = ("body_en", "body_bn", "body_ar")
    uploaded_image_fields = ("image",)
    clear_image = serializers.BooleanField(required=False, write_only=True)
    image_src = serializers.SerializerMethodField()

    class Meta:
        model = PageBlock
        fields = [
            "id",
            "page",
            "section",
            "slug",
            "title_en",
            "title_bn",
            "title_ar",
            "body_en",
            "body_bn",
            "body_ar",
            "image",
            "clear_image",
            "image_url",
            "image_src",
            "icon",
            "order",
        ]
        extra_kwargs = {"slug": {"required": False, "allow_blank": True}}

    def validate(self, attrs):
        attrs = super().validate(attrs)
        if not attrs.get("slug") and not getattr(self.instance, "slug", ""):
            from content.api.staff.serializers.mixins import unique_slug

            title = attrs.get("title_en") or attrs.get("body_en") or attrs.get("section") or "block"
            attrs["slug"] = unique_slug(PageBlock, title, self.instance)
        elif attrs.get("slug") == "":
            attrs.pop("slug")
        return attrs

    def get_image_src(self, obj):
        return media_or_static(self.context.get("request"), obj.image_src)


class StaffHeroSlideSerializer(serializers.ModelSerializer):
    image_src = serializers.SerializerMethodField()

    class Meta:
        model = HeroSlide
        fields = ["id", "image", "image_src", "order"]
        extra_kwargs = {"image": {"required": True}}

    def get_image_src(self, obj):
        return abs_url(self.context.get("request"), obj.image.url if obj.image else "")


class StaffHomeStatSerializer(serializers.ModelSerializer):
    class Meta:
        model = HomeStat
        fields = ["id", "value", "label_en", "label_bn", "label_ar", "icon", "order"]


class StaffWhyChooseSerializer(SanitizeHtmlMixin, ClearUploadedImagesMixin, serializers.ModelSerializer):
    html_fields = ("description_en", "description_bn", "description_ar")
    uploaded_image_fields = ("image",)
    clear_image = serializers.BooleanField(required=False, write_only=True)
    image_src = serializers.SerializerMethodField()

    class Meta:
        model = WhyChooseItem
        fields = [
            "id",
            "title_en",
            "title_bn",
            "title_ar",
            "description_en",
            "description_bn",
            "description_ar",
            "icon",
            "image",
            "clear_image",
            "image_url",
            "image_src",
            "order",
        ]

    def get_image_src(self, obj):
        return abs_url(self.context.get("request"), obj.image_src)


class StaffTestimonialSerializer(SanitizeHtmlMixin, ClearUploadedImagesMixin, serializers.ModelSerializer):
    html_fields = ("quote_en", "quote_bn", "quote_ar")
    uploaded_image_fields = ("image",)
    clear_image = serializers.BooleanField(required=False, write_only=True)
    image_src = serializers.SerializerMethodField()

    class Meta:
        model = Testimonial
        fields = [
            "id",
            "name_en",
            "name_bn",
            "role",
            "quote_en",
            "quote_bn",
            "quote_ar",
            "spoken_on",
            "rating",
            "facebook_url",
            "image",
            "clear_image",
            "image_url",
            "image_src",
            "order",
        ]

    def validate_rating(self, value):
        if value > 5:
            raise serializers.ValidationError("Use a rating from 0 to 5.")
        return value

    def get_image_src(self, obj):
        return abs_url(self.context.get("request"), obj.image_src)
