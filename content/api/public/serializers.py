from rest_framework import serializers

from content.models import (
    AboutPage,
    ContactMessage,
    CurriculumDocument,
    CurriculumGrade,
    Event,
    Facility,
    GalleryAlbum,
    GalleryImage,
    HomeContent,
    HomeSection,
    PageBlock,
    HomeStat,
    Leader,
    NewsPost,
    SiteSettings,
    Subject,
    Testimonial,
    WhyChooseItem,
)


def lang_of(context) -> str:
    request = context.get("request")
    lang = request.query_params.get("lang") if request else None
    if lang in ("bn", "en", "ar"):
        return lang
    return "bn"


def copy_of(obj, field: str) -> dict:
    if obj is None:
        return {"bn": "", "en": "", "ar": ""}
    return {
        "bn": getattr(obj, f"{field}_bn", "") or "",
        "en": getattr(obj, f"{field}_en", "") or "",
        "ar": getattr(obj, f"{field}_ar", "") or "",
    }


def loc(obj, field: str, lang: str) -> str:
    return obj.localized(field, lang)


def abs_url(request, path: str) -> str:
    if not path:
        return ""
    if path.startswith("http"):
        return path
    if request:
        return request.build_absolute_uri(path)
    return path


def media_or_static(request, path: str) -> str:
    """Uploaded media is absolute. Files in the site's public folder stay relative."""
    if not path:
        return ""
    if path.startswith("http"):
        return path
    if path.startswith("/") and not path.startswith("/media/"):
        return path
    return abs_url(request, path)


class SiteSettingsSerializer(serializers.ModelSerializer):
    school_name = serializers.SerializerMethodField()
    tagline = serializers.SerializerMethodField()
    address = serializers.SerializerMethodField()
    office_hours = serializers.SerializerMethodField()
    admission_announcement = serializers.SerializerMethodField()
    logo = serializers.SerializerMethodField()

    class Meta:
        model = SiteSettings
        fields = [
            "school_name",
            "tagline",
            "logo",
            "address",
            "phone_primary",
            "phone_secondary",
            "email",
            "map_embed_url",
            "office_hours",
            "facebook_url",
            "youtube_url",
            "instagram_url",
            "whatsapp_url",
            "admission_open",
            "admission_announcement",
        ]

    def get_school_name(self, obj):
        return loc(obj, "school_name", lang_of(self.context))

    def get_tagline(self, obj):
        return loc(obj, "tagline", lang_of(self.context))

    def get_address(self, obj):
        return loc(obj, "address", lang_of(self.context))

    def get_office_hours(self, obj):
        return loc(obj, "office_hours", lang_of(self.context))

    def get_admission_announcement(self, obj):
        return loc(obj, "admission_announcement", lang_of(self.context))

    def get_logo(self, obj):
        return abs_url(self.context.get("request"), obj.logo_src)


class HomeContentSerializer(serializers.ModelSerializer):
    hero_title = serializers.SerializerMethodField()
    hero_subtitle = serializers.SerializerMethodField()
    hero_image_url = serializers.SerializerMethodField()
    welcome = serializers.SerializerMethodField()
    about_preview = serializers.SerializerMethodField()
    principal_name = serializers.SerializerMethodField()
    principal_title = serializers.SerializerMethodField()
    principal_message = serializers.SerializerMethodField()
    principal_message_texts = serializers.SerializerMethodField()
    principal_photo_url = serializers.SerializerMethodField()
    chairman_name = serializers.SerializerMethodField()
    chairman_title = serializers.SerializerMethodField()
    chairman_message = serializers.SerializerMethodField()
    chairman_message_texts = serializers.SerializerMethodField()
    chairman_photo_url = serializers.SerializerMethodField()
    goals = serializers.SerializerMethodField()
    goals_texts = serializers.SerializerMethodField()
    beacon = serializers.SerializerMethodField()
    beacon_texts = serializers.SerializerMethodField()
    dreams = serializers.SerializerMethodField()
    dreams_texts = serializers.SerializerMethodField()
    child_gain = serializers.SerializerMethodField()
    child_gain_texts = serializers.SerializerMethodField()
    holistic_texts = serializers.SerializerMethodField()
    tuition_texts = serializers.SerializerMethodField()
    holistic = serializers.SerializerMethodField()
    admission_procedures = serializers.SerializerMethodField()
    tuition = serializers.SerializerMethodField()
    uniform = serializers.SerializerMethodField()
    uniform_texts = serializers.SerializerMethodField()
    portal = serializers.SerializerMethodField()
    portal_texts = serializers.SerializerMethodField()
    fee_pay = serializers.SerializerMethodField()
    fee_pay_texts = serializers.SerializerMethodField()

    class Meta:
        model = HomeContent
        fields = [
            "hero_title",
            "hero_subtitle",
            "hero_image_url",
            "welcome",
            "about_preview",
            "principal_name",
            "principal_title",
            "principal_message",
            "principal_photo_url",
            "chairman_name",
            "chairman_title",
            "chairman_message",
            "chairman_photo_url",
            "goals",
            "goals_texts",
            "beacon",
            "beacon_texts",
            "chairman_message_texts",
            "principal_message_texts",
            "dreams",
            "dreams_texts",
            "child_gain",
            "child_gain_texts",
            "holistic",
            "holistic_texts",
            "admission_procedures",
            "tuition",
            "tuition_texts",
            "uniform",
            "uniform_texts",
            "portal",
            "portal_texts",
            "fee_pay",
            "fee_pay_texts",
        ]

    def get_hero_title(self, obj):
        return loc(obj, "hero_title", lang_of(self.context))

    def get_hero_subtitle(self, obj):
        return loc(obj, "hero_subtitle", lang_of(self.context))

    def get_hero_image_url(self, obj):
        return abs_url(self.context.get("request"), obj.hero_image_src)

    def get_welcome(self, obj):
        return loc(obj, "welcome", lang_of(self.context))

    def get_about_preview(self, obj):
        return loc(obj, "about_preview", lang_of(self.context))

    def get_principal_name(self, obj):
        return loc(obj, "principal_name", lang_of(self.context))

    def get_principal_title(self, obj):
        return loc(obj, "principal_title", lang_of(self.context))

    def get_principal_message(self, obj):
        return loc(obj, "principal_message", lang_of(self.context))

    def get_principal_message_texts(self, obj):
        return copy_of(obj, "principal_message")

    def get_principal_photo_url(self, obj):
        return abs_url(self.context.get("request"), obj.principal_photo_src)

    def get_chairman_name(self, obj):
        return loc(obj, "chairman_name", lang_of(self.context))

    def get_chairman_title(self, obj):
        return loc(obj, "chairman_title", lang_of(self.context))

    def get_chairman_message(self, obj):
        return loc(obj, "chairman_message", lang_of(self.context))

    def get_chairman_message_texts(self, obj):
        return copy_of(obj, "chairman_message")

    def get_chairman_photo_url(self, obj):
        return abs_url(self.context.get("request"), obj.chairman_photo_src)

    def get_goals(self, obj):
        return loc(obj, "goals", lang_of(self.context))

    def get_goals_texts(self, obj):
        return copy_of(obj, "goals")

    def get_beacon(self, obj):
        return loc(obj, "beacon", lang_of(self.context))

    def get_beacon_texts(self, obj):
        return copy_of(obj, "beacon")

    def get_dreams(self, obj):
        return loc(obj, "dreams", lang_of(self.context))

    def get_dreams_texts(self, obj):
        return copy_of(obj, "dreams")

    def get_child_gain(self, obj):
        return loc(obj, "child_gain", lang_of(self.context))

    def get_child_gain_texts(self, obj):
        return copy_of(obj, "child_gain")

    def get_holistic(self, obj):
        return loc(obj, "holistic", lang_of(self.context))

    def get_holistic_texts(self, obj):
        return copy_of(obj, "holistic")

    def get_admission_procedures(self, obj):
        return loc(obj, "admission_procedures", lang_of(self.context))

    def get_tuition(self, obj):
        return loc(obj, "tuition", lang_of(self.context))

    def get_tuition_texts(self, obj):
        return copy_of(obj, "tuition")

    def get_uniform(self, obj):
        return loc(obj, "uniform", lang_of(self.context))

    def get_uniform_texts(self, obj):
        return copy_of(obj, "uniform")

    def get_portal(self, obj):
        return loc(obj, "portal", lang_of(self.context))

    def get_portal_texts(self, obj):
        return copy_of(obj, "portal")

    def get_fee_pay(self, obj):
        return loc(obj, "fee_pay", lang_of(self.context))

    def get_fee_pay_texts(self, obj):
        return copy_of(obj, "fee_pay")


class HomeSectionSerializer(serializers.ModelSerializer):
    title = serializers.SerializerMethodField()
    description = serializers.SerializerMethodField()
    image = serializers.SerializerMethodField()

    class Meta:
        model = HomeSection
        fields = ["id", "title", "description", "image"]

    def get_title(self, obj):
        return loc(obj, "title", lang_of(self.context))

    def get_description(self, obj):
        return loc(obj, "description", lang_of(self.context))

    def get_image(self, obj):
        return media_or_static(self.context.get("request"), obj.image_src)


class HomeStatSerializer(serializers.ModelSerializer):
    label = serializers.SerializerMethodField()

    class Meta:
        model = HomeStat
        fields = ["id", "value", "label", "icon"]

    def get_label(self, obj):
        return loc(obj, "label", lang_of(self.context))


class WhyChooseSerializer(serializers.ModelSerializer):
    title = serializers.SerializerMethodField()
    description = serializers.SerializerMethodField()
    image = serializers.SerializerMethodField()

    class Meta:
        model = WhyChooseItem
        fields = ["id", "title", "description", "icon", "image"]

    def get_title(self, obj):
        return loc(obj, "title", lang_of(self.context))

    def get_description(self, obj):
        return loc(obj, "description", lang_of(self.context))

    def get_image(self, obj):
        return abs_url(self.context.get("request"), obj.image_src)


class TestimonialSerializer(serializers.ModelSerializer):
    name = serializers.SerializerMethodField()
    quote = serializers.SerializerMethodField()
    image = serializers.SerializerMethodField()

    class Meta:
        model = Testimonial
        fields = ["id", "name", "role", "quote", "spoken_on", "rating", "facebook_url", "image"]

    def get_name(self, obj):
        return loc(obj, "name", lang_of(self.context))

    def get_quote(self, obj):
        return loc(obj, "quote", lang_of(self.context))

    def get_image(self, obj):
        return abs_url(self.context.get("request"), obj.image_src)


class AboutPageSerializer(serializers.ModelSerializer):
    introduction = serializers.SerializerMethodField()
    introduction_texts = serializers.SerializerMethodField()
    vision = serializers.SerializerMethodField()
    vision_texts = serializers.SerializerMethodField()
    mission = serializers.SerializerMethodField()
    mission_texts = serializers.SerializerMethodField()
    history = serializers.SerializerMethodField()
    history_texts = serializers.SerializerMethodField()
    quranic_approach = serializers.SerializerMethodField()
    quranic_approach_texts = serializers.SerializerMethodField()
    principal_message = serializers.SerializerMethodField()
    principal_message_texts = serializers.SerializerMethodField()

    class Meta:
        model = AboutPage
        fields = [
            "introduction",
            "introduction_texts",
            "vision",
            "vision_texts",
            "mission",
            "mission_texts",
            "history",
            "history_texts",
            "quranic_approach",
            "quranic_approach_texts",
            "principal_message",
            "principal_message_texts",
        ]

    def get_introduction(self, obj):
        return loc(obj, "introduction", lang_of(self.context))

    def get_introduction_texts(self, obj):
        return copy_of(obj, "introduction")

    def get_vision(self, obj):
        return loc(obj, "vision", lang_of(self.context))

    def get_vision_texts(self, obj):
        return copy_of(obj, "vision")

    def get_mission(self, obj):
        return loc(obj, "mission", lang_of(self.context))

    def get_mission_texts(self, obj):
        return copy_of(obj, "mission")

    def get_history(self, obj):
        return loc(obj, "history", lang_of(self.context))

    def get_history_texts(self, obj):
        return copy_of(obj, "history")

    def get_quranic_approach(self, obj):
        return loc(obj, "quranic_approach", lang_of(self.context))

    def get_quranic_approach_texts(self, obj):
        return copy_of(obj, "quranic_approach")

    def get_principal_message(self, obj):
        return loc(obj, "principal_message", lang_of(self.context))

    def get_principal_message_texts(self, obj):
        return copy_of(obj, "principal_message")


class LeaderSerializer(serializers.ModelSerializer):
    name = serializers.SerializerMethodField()
    role = serializers.SerializerMethodField()
    bio = serializers.SerializerMethodField()
    bio_texts = serializers.SerializerMethodField()
    photo_url = serializers.SerializerMethodField()

    class Meta:
        model = Leader
        fields = ["id", "name", "role", "bio", "bio_texts", "photo_url", "panel"]

    def get_name(self, obj):
        return loc(obj, "name", lang_of(self.context))

    def get_role(self, obj):
        return loc(obj, "role", lang_of(self.context))

    def get_bio(self, obj):
        return loc(obj, "bio", lang_of(self.context))

    def get_bio_texts(self, obj):
        return copy_of(obj, "bio")

    def get_photo_url(self, obj):
        return abs_url(self.context.get("request"), obj.photo_src)


class FacilitySerializer(serializers.ModelSerializer):
    title = serializers.SerializerMethodField()
    description = serializers.SerializerMethodField()
    image_url = serializers.SerializerMethodField()

    class Meta:
        model = Facility
        fields = ["id", "title", "description", "image_url"]

    def get_title(self, obj):
        return loc(obj, "title", lang_of(self.context))

    def get_description(self, obj):
        return loc(obj, "description", lang_of(self.context))

    def get_image_url(self, obj):
        return abs_url(self.context.get("request"), obj.image_src)


class SubjectSerializer(serializers.ModelSerializer):
    name = serializers.SerializerMethodField()
    description = serializers.SerializerMethodField()

    class Meta:
        model = Subject
        fields = ["id", "name", "category", "description"]

    def get_name(self, obj):
        return loc(obj, "name", lang_of(self.context))

    def get_description(self, obj):
        return loc(obj, "description", lang_of(self.context))


class CurriculumDocumentSerializer(serializers.ModelSerializer):
    title = serializers.SerializerMethodField()
    download_url = serializers.SerializerMethodField()

    class Meta:
        model = CurriculumDocument
        fields = ["id", "title", "download_url"]

    def get_title(self, obj):
        return loc(obj, "title", lang_of(self.context))

    def get_download_url(self, obj):
        return abs_url(self.context.get("request"), obj.download_url)


class CurriculumGradeSerializer(serializers.ModelSerializer):
    name = serializers.SerializerMethodField()
    description = serializers.SerializerMethodField()
    description_texts = serializers.SerializerMethodField()
    image = serializers.SerializerMethodField()
    subjects = SubjectSerializer(many=True, read_only=True)
    documents = CurriculumDocumentSerializer(many=True, read_only=True)

    class Meta:
        model = CurriculumGrade
        fields = ["id", "slug", "name", "description", "description_texts", "image", "subjects", "documents"]

    def get_name(self, obj):
        return loc(obj, "name", lang_of(self.context))

    def get_description(self, obj):
        return loc(obj, "description", lang_of(self.context))

    def get_description_texts(self, obj):
        return copy_of(obj, "description")

    def get_image(self, obj):
        return media_or_static(self.context.get("request"), obj.image_src)


class PageBlockSerializer(serializers.ModelSerializer):
    title = serializers.SerializerMethodField()
    title_texts = serializers.SerializerMethodField()
    body = serializers.SerializerMethodField()
    body_texts = serializers.SerializerMethodField()
    image = serializers.SerializerMethodField()

    class Meta:
        model = PageBlock
        fields = ["slug", "section", "title", "title_texts", "body", "body_texts", "image", "icon", "order"]

    def get_title(self, obj):
        return loc(obj, "title", lang_of(self.context))

    def get_title_texts(self, obj):
        return copy_of(obj, "title")

    def get_body(self, obj):
        return loc(obj, "body", lang_of(self.context))

    def get_body_texts(self, obj):
        return copy_of(obj, "body")

    def get_image(self, obj):
        return media_or_static(self.context.get("request"), obj.image_src)


class EventListSerializer(serializers.ModelSerializer):
    title = serializers.SerializerMethodField()
    location = serializers.SerializerMethodField()
    image = serializers.SerializerMethodField()

    class Meta:
        model = Event
        fields = ["slug", "title", "start_at", "end_at", "location", "image"]

    def get_title(self, obj):
        return loc(obj, "title", lang_of(self.context))

    def get_location(self, obj):
        return loc(obj, "location", lang_of(self.context))

    def get_image(self, obj):
        return abs_url(self.context.get("request"), obj.image_src)


class EventDetailSerializer(EventListSerializer):
    description = serializers.SerializerMethodField()

    class Meta(EventListSerializer.Meta):
        fields = EventListSerializer.Meta.fields + ["description"]

    def get_description(self, obj):
        return loc(obj, "description", lang_of(self.context))


class NewsListSerializer(serializers.ModelSerializer):
    title = serializers.SerializerMethodField()
    image = serializers.SerializerMethodField()

    class Meta:
        model = NewsPost
        fields = ["slug", "title", "category", "published_at", "image", "is_important"]

    def get_title(self, obj):
        return loc(obj, "title", lang_of(self.context))

    def get_image(self, obj):
        return abs_url(self.context.get("request"), obj.image_src)


class NewsDetailSerializer(NewsListSerializer):
    description = serializers.SerializerMethodField()

    class Meta(NewsListSerializer.Meta):
        fields = NewsListSerializer.Meta.fields + ["description"]

    def get_description(self, obj):
        return loc(obj, "description", lang_of(self.context))


class GalleryImageSerializer(serializers.ModelSerializer):
    caption = serializers.SerializerMethodField()
    image = serializers.SerializerMethodField()

    class Meta:
        model = GalleryImage
        fields = ["id", "image", "caption"]

    def get_caption(self, obj):
        return loc(obj, "caption", lang_of(self.context))

    def get_image(self, obj):
        return abs_url(self.context.get("request"), obj.image_src)


class GalleryAlbumSerializer(serializers.ModelSerializer):
    title = serializers.SerializerMethodField()
    description = serializers.SerializerMethodField()
    cover_image_url = serializers.SerializerMethodField()
    images = GalleryImageSerializer(many=True, read_only=True)

    class Meta:
        model = GalleryAlbum
        fields = ["slug", "title", "category", "description", "cover_image_url", "images"]

    def get_title(self, obj):
        return loc(obj, "title", lang_of(self.context))

    def get_description(self, obj):
        return loc(obj, "description", lang_of(self.context))

    def get_cover_image_url(self, obj):
        return abs_url(self.context.get("request"), obj.cover_image_src)


class ContactMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactMessage
        fields = ["name", "email", "phone", "subject", "message"]
