from django.db import models


class BilingualMixin:
    def localized(self, field: str, lang: str) -> str:
        if lang not in ("bn", "en", "ar"):
            lang = "en"
        order = {"bn": ("bn", "en", "ar"), "en": ("en", "bn", "ar"), "ar": ("ar", "en", "bn")}[lang]
        for code in order:
            value = getattr(self, f"{field}_{code}", "") or ""
            if value:
                return value
        return ""


def public_image(instance, filename: str) -> str:
    return f"{instance._meta.model_name}/{filename}"


class SiteSettings(BilingualMixin, models.Model):
    school_name_en = models.CharField(max_length=200)
    school_name_bn = models.CharField(max_length=200)
    tagline_en = models.CharField(max_length=300, blank=True)
    tagline_bn = models.CharField(max_length=300, blank=True)
    logo = models.ImageField(upload_to="branding/", blank=True)
    logo_url = models.URLField(blank=True)
    address_en = models.CharField(max_length=400)
    address_bn = models.CharField(max_length=400)
    phone_primary = models.CharField(max_length=40)
    phone_secondary = models.CharField(max_length=40, blank=True)
    email = models.EmailField()
    map_embed_url = models.URLField(max_length=800, blank=True)
    office_hours_en = models.CharField(max_length=200)
    office_hours_bn = models.CharField(max_length=200)
    facebook_url = models.URLField(blank=True)
    youtube_url = models.URLField(blank=True)
    instagram_url = models.URLField(blank=True)
    whatsapp_url = models.URLField(blank=True)
    admission_open = models.BooleanField(default=True)
    admission_announcement_en = models.TextField(blank=True)
    admission_announcement_bn = models.TextField(blank=True)
    admission_announcement_ar = models.TextField(blank=True)

    class Meta:
        verbose_name = "Site settings"
        verbose_name_plural = "Site settings"

    def __str__(self) -> str:
        return self.school_name_en

    @property
    def logo_src(self) -> str:
        if self.logo:
            return self.logo.url
        return self.logo_url


class HomeContent(BilingualMixin, models.Model):
    hero_title_en = models.CharField(max_length=250)
    hero_title_bn = models.CharField(max_length=250)
    hero_title_ar = models.CharField(max_length=250, blank=True)
    hero_subtitle_en = models.TextField()
    hero_subtitle_bn = models.TextField()
    hero_subtitle_ar = models.TextField(blank=True)
    hero_image = models.ImageField(upload_to="home/", blank=True)
    hero_image_url = models.URLField(blank=True)
    welcome_en = models.TextField()
    welcome_bn = models.TextField()
    welcome_ar = models.TextField(blank=True)
    about_preview_en = models.TextField()
    about_preview_bn = models.TextField()
    about_preview_ar = models.TextField(blank=True)
    principal_name_en = models.CharField(max_length=120)
    principal_name_bn = models.CharField(max_length=120)
    principal_name_ar = models.CharField(max_length=120, blank=True)
    principal_title_en = models.CharField(max_length=400)
    principal_title_bn = models.CharField(max_length=400)
    principal_title_ar = models.CharField(max_length=400, blank=True)
    principal_message_en = models.TextField()
    principal_message_bn = models.TextField()
    principal_message_ar = models.TextField(blank=True)
    principal_photo = models.ImageField(upload_to="home/", blank=True)
    principal_photo_url = models.URLField(blank=True)
    chairman_name_en = models.CharField(max_length=120, blank=True)
    chairman_name_bn = models.CharField(max_length=120, blank=True)
    chairman_name_ar = models.CharField(max_length=120, blank=True)
    chairman_title_en = models.CharField(max_length=400, blank=True)
    chairman_title_bn = models.CharField(max_length=400, blank=True)
    chairman_title_ar = models.CharField(max_length=400, blank=True)
    chairman_message_en = models.TextField(blank=True)
    chairman_message_bn = models.TextField(blank=True)
    chairman_message_ar = models.TextField(blank=True)
    chairman_photo = models.ImageField(upload_to="home/", blank=True)
    chairman_photo_url = models.URLField(blank=True)
    goals_en = models.TextField(blank=True)
    goals_bn = models.TextField(blank=True)
    goals_ar = models.TextField(blank=True)
    beacon_en = models.TextField(blank=True)
    beacon_bn = models.TextField(blank=True)
    beacon_ar = models.TextField(blank=True)
    dreams_en = models.TextField(blank=True)
    dreams_bn = models.TextField(blank=True)
    dreams_ar = models.TextField(blank=True)
    child_gain_en = models.TextField(blank=True)
    child_gain_bn = models.TextField(blank=True)
    child_gain_ar = models.TextField(blank=True)
    holistic_en = models.TextField(blank=True)
    holistic_bn = models.TextField(blank=True)
    holistic_ar = models.TextField(blank=True)
    admission_procedures_en = models.TextField(blank=True)
    admission_procedures_bn = models.TextField(blank=True)
    admission_procedures_ar = models.TextField(blank=True)
    tuition_en = models.TextField(blank=True)
    tuition_bn = models.TextField(blank=True)
    tuition_ar = models.TextField(blank=True)
    uniform_en = models.TextField(blank=True)
    uniform_bn = models.TextField(blank=True)
    uniform_ar = models.TextField(blank=True)
    portal_en = models.TextField(blank=True)
    portal_bn = models.TextField(blank=True)
    portal_ar = models.TextField(blank=True)
    fee_pay_en = models.TextField(blank=True)
    fee_pay_bn = models.TextField(blank=True)
    fee_pay_ar = models.TextField(blank=True)

    class Meta:
        verbose_name = "Home content"
        verbose_name_plural = "Home content"

    def __str__(self) -> str:
        return "Homepage content"

    @property
    def hero_image_src(self) -> str:
        if self.hero_image:
            return self.hero_image.url
        return self.hero_image_url

    @property
    def principal_photo_src(self) -> str:
        if self.principal_photo:
            return self.principal_photo.url
        return self.principal_photo_url

    @property
    def chairman_photo_src(self) -> str:
        if self.chairman_photo:
            return self.chairman_photo.url
        return self.chairman_photo_url


class HomeSection(BilingualMixin, models.Model):
    """A homepage block staff can add: a title and a description, in three languages."""

    title_en = models.CharField(max_length=200)
    title_bn = models.CharField(max_length=200, blank=True)
    title_ar = models.CharField(max_length=200, blank=True)
    description_en = models.TextField()
    description_bn = models.TextField(blank=True)
    description_ar = models.TextField(blank=True)
    image = models.ImageField(upload_to="sections/", blank=True)
    image_url = models.URLField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self) -> str:
        return self.title_en

    @property
    def image_src(self) -> str:
        if self.image:
            return self.image.url
        return self.image_url


class SectionImage(models.Model):
    """One photo for a public section. Staff can upload, replace, or remove it."""

    page = models.CharField(max_length=40)
    key = models.SlugField(max_length=80)
    image = models.ImageField(upload_to="sections/", blank=True)
    image_url = models.URLField(blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["page", "key"], name="section_image_page_key"),
        ]
        ordering = ["page", "key"]

    def __str__(self) -> str:
        return f"{self.page}:{self.key}"

    @property
    def image_src(self) -> str:
        if self.image:
            return self.image.url
        return self.image_url


class PageBlock(BilingualMixin, models.Model):
    """A card or paragraph inside a public section, edited from the admin."""

    page = models.CharField(max_length=40, default="home")
    section = models.CharField(max_length=40)
    slug = models.SlugField(max_length=80, unique=True)
    title_en = models.CharField(max_length=400, blank=True)
    title_bn = models.CharField(max_length=400, blank=True)
    title_ar = models.CharField(max_length=400, blank=True)
    body_en = models.TextField(blank=True)
    body_bn = models.TextField(blank=True)
    body_ar = models.TextField(blank=True)
    image = models.ImageField(upload_to="blocks/", blank=True)
    image_url = models.URLField(blank=True)
    icon = models.CharField(max_length=40, blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["page", "section", "order", "id"]
        indexes = [
            models.Index(fields=["page", "section", "order"], name="block_page_section"),
        ]

    def __str__(self) -> str:
        return self.title_en or self.slug

    @property
    def image_src(self) -> str:
        if self.image:
            return self.image.url
        return self.image_url


class HeroSlide(models.Model):
    image = models.ImageField(upload_to="home/slides/")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self) -> str:
        return f"Hero slide {self.pk}"


STAT_ICONS = (
    ("users", "Students"),
    ("graduation-cap", "Teachers"),
    ("award", "Award"),
    ("sparkles", "Experience"),
)


class HomeStat(BilingualMixin, models.Model):
    value = models.CharField(max_length=40)
    label_en = models.CharField(max_length=80)
    label_bn = models.CharField(max_length=80)
    label_ar = models.CharField(max_length=80, blank=True)
    icon = models.CharField(max_length=40, choices=STAT_ICONS, default="users")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self) -> str:
        return f"{self.value} {self.label_en}"


class WhyChooseItem(BilingualMixin, models.Model):
    title_en = models.CharField(max_length=150)
    title_bn = models.CharField(max_length=150)
    title_ar = models.CharField(max_length=150, blank=True)
    description_en = models.TextField()
    description_bn = models.TextField()
    description_ar = models.TextField(blank=True)
    icon = models.CharField(max_length=40, default="book")
    image = models.ImageField(upload_to="why/", blank=True)
    image_url = models.URLField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self) -> str:
        return self.title_en

    @property
    def image_src(self) -> str:
        if self.image:
            return self.image.url
        return self.image_url


class Testimonial(BilingualMixin, models.Model):
    GUARDIAN = "guardian"
    STUDENT = "student"
    ROLE_CHOICES = (
        (GUARDIAN, "Guardian"),
        (STUDENT, "Student"),
    )

    name_en = models.CharField(max_length=120)
    name_bn = models.CharField(max_length=120)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default=GUARDIAN)
    quote_en = models.TextField()
    quote_bn = models.TextField()
    quote_ar = models.TextField(blank=True)
    spoken_on = models.DateTimeField(null=True, blank=True)
    rating = models.PositiveSmallIntegerField(default=5)
    facebook_url = models.URLField(blank=True)
    image = models.ImageField(upload_to="testimonials/", blank=True)
    image_url = models.URLField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self) -> str:
        return self.name_en

    @property
    def image_src(self) -> str:
        if self.image:
            return self.image.url
        return self.image_url


class AboutPage(BilingualMixin, models.Model):
    introduction_en = models.TextField()
    introduction_bn = models.TextField()
    introduction_ar = models.TextField(blank=True)
    vision_en = models.TextField()
    vision_bn = models.TextField()
    vision_ar = models.TextField(blank=True)
    mission_en = models.TextField()
    mission_bn = models.TextField()
    mission_ar = models.TextField(blank=True)
    history_en = models.TextField()
    history_bn = models.TextField()
    history_ar = models.TextField(blank=True)
    quranic_approach_en = models.TextField()
    quranic_approach_bn = models.TextField()
    quranic_approach_ar = models.TextField(blank=True)
    principal_message_en = models.TextField()
    principal_message_bn = models.TextField()
    principal_message_ar = models.TextField(blank=True)

    class Meta:
        verbose_name = "About page"
        verbose_name_plural = "About page"

    def __str__(self) -> str:
        return "About page"


class PersonPanel(models.TextChoices):
    CHAIRMAN = "chairman", "Chairman"
    PRINCIPAL = "principal", "Principal"
    DIRECTOR = "director", "Director"
    TEACHER = "teacher", "Teacher"
    ADVISOR = "advisor", "Advisor"


def panel_for_role(role_en: str, role_bn: str = "") -> str:
    """Place a person by the role they hold at this school.

    A title from another institution does not decide the panel. Someone who
    is principal of another madrasa and an advisor here stays an advisor.
    """
    text = f"{role_en}\n{role_bn}".lower()
    is_advisor = "advisor" in text or "উপদেষ্টা" in text
    if not is_advisor and ("chairman" in text or "চেয়ারম্যান" in text):
        return PersonPanel.CHAIRMAN
    if not is_advisor and (
        "principal" in text or "প্রিন্সিপাল" in text or "অধ্যক্ষ" in text
    ):
        return PersonPanel.PRINCIPAL
    if not is_advisor and (
        "teacher" in text or "শিক্ষক" in text or "উস্তাদ" in text or "উস্তাজা" in text
    ):
        return PersonPanel.TEACHER
    if not is_advisor and ("director" in text or "পরিচালক" in text):
        return PersonPanel.DIRECTOR
    if is_advisor:
        return PersonPanel.ADVISOR
    return PersonPanel.DIRECTOR


class Leader(BilingualMixin, models.Model):
    name_en = models.CharField(max_length=120)
    name_bn = models.CharField(max_length=120)
    name_ar = models.CharField(max_length=120, blank=True)
    role_en = models.CharField(max_length=400)
    role_bn = models.CharField(max_length=400)
    role_ar = models.CharField(max_length=400, blank=True)
    bio_en = models.TextField(blank=True)
    bio_bn = models.TextField(blank=True)
    bio_ar = models.TextField(blank=True)
    photo = models.ImageField(upload_to="leaders/", blank=True)
    photo_url = models.URLField(blank=True)
    panel = models.CharField(
        max_length=20,
        choices=PersonPanel.choices,
        default=PersonPanel.ADVISOR,
    )
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]
        indexes = [
            models.Index(fields=["panel", "order"], name="leader_panel_order"),
        ]

    def __str__(self) -> str:
        return self.name_en

    @property
    def photo_src(self) -> str:
        if self.photo:
            return self.photo.url
        return self.photo_url


class Facility(BilingualMixin, models.Model):
    title_en = models.CharField(max_length=150)
    title_bn = models.CharField(max_length=150)
    title_ar = models.CharField(max_length=150, blank=True)
    description_en = models.TextField()
    description_bn = models.TextField()
    description_ar = models.TextField(blank=True)
    image = models.ImageField(upload_to="facilities/", blank=True)
    image_url = models.URLField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]
        verbose_name_plural = "Facilities"

    def __str__(self) -> str:
        return self.title_en

    @property
    def image_src(self) -> str:
        if self.image:
            return self.image.url
        return self.image_url


class CurriculumGrade(BilingualMixin, models.Model):
    slug = models.SlugField(unique=True)
    name_en = models.CharField(max_length=120)
    name_bn = models.CharField(max_length=120)
    name_ar = models.CharField(max_length=120, blank=True)
    description_en = models.TextField()
    description_bn = models.TextField()
    description_ar = models.TextField(blank=True)
    image = models.ImageField(upload_to="curriculum/", blank=True)
    image_url = models.URLField(blank=True)
    order = models.PositiveIntegerField(default=0)
    open_for_admission = models.BooleanField(default=False)
    listed_on_curriculum = models.BooleanField(default=True)

    class Meta:
        ordering = ["order"]
        indexes = [
            models.Index(fields=["listed_on_curriculum", "order"], name="grade_listed_order"),
        ]

    def __str__(self) -> str:
        return self.name_en

    @property
    def image_src(self) -> str:
        if self.image:
            return self.image.url
        return self.image_url

    @property
    def fee_amount(self) -> str:
        # This class's own admission fee only — deliberately NOT
        # admissions.eligibility.fee_for_grade(), which falls back to the
        # school-wide default fee when a class has none of its own. That
        # fallback is correct for "what does an applicant actually pay,"
        # but wrong here: the staff editor needs to show/edit this specific
        # class's fee, not silently display someone else's amount as if it
        # were this class's setting. Import is local to avoid a circular
        # import (admissions already imports CurriculumGrade from here).
        if not self.pk:
            return ""
        from admissions.models import AdmissionFee

        fee = AdmissionFee.objects.filter(grade=self, is_active=True).first()
        return str(fee.amount) if fee else ""


class SubjectCategory(models.TextChoices):
    QURANIC = "quranic", "Qur'anic studies"
    ISLAMIC = "islamic", "Islamic studies"
    GENERAL = "general", "General education"
    COCURRICULAR = "cocurricular", "Co-curricular"


class Subject(BilingualMixin, models.Model):
    grade = models.ForeignKey(
        CurriculumGrade, on_delete=models.CASCADE, related_name="subjects"
    )
    name_en = models.CharField(max_length=150)
    name_bn = models.CharField(max_length=150)
    name_ar = models.CharField(max_length=150, blank=True)
    category = models.CharField(max_length=20, choices=SubjectCategory.choices)
    description_en = models.TextField(blank=True)
    description_bn = models.TextField(blank=True)
    description_ar = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self) -> str:
        return f"{self.grade.name_en} — {self.name_en}"


class CurriculumDocument(BilingualMixin, models.Model):
    title_en = models.CharField(max_length=200)
    title_bn = models.CharField(max_length=200)
    title_ar = models.CharField(max_length=200, blank=True)
    file = models.FileField(upload_to="curriculum/", blank=True)
    file_url = models.URLField(blank=True)
    grade = models.ForeignKey(
        CurriculumGrade,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="documents",
    )
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self) -> str:
        return self.title_en

    @property
    def download_url(self) -> str:
        if self.file:
            return self.file.url
        return self.file_url


class Event(BilingualMixin, models.Model):
    slug = models.SlugField(unique=True)
    title_en = models.CharField(max_length=200)
    title_bn = models.CharField(max_length=200)
    title_ar = models.CharField(max_length=200, blank=True)
    start_at = models.DateTimeField()
    end_at = models.DateTimeField(null=True, blank=True)
    location_en = models.CharField(max_length=200)
    location_bn = models.CharField(max_length=200)
    description_en = models.TextField()
    description_bn = models.TextField()
    description_ar = models.TextField(blank=True)
    image = models.ImageField(upload_to="events/", blank=True)
    image_url = models.URLField(blank=True)
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ["-start_at"]
        indexes = [
            models.Index(fields=["is_published", "-start_at"], name="event_published_start"),
        ]

    def __str__(self) -> str:
        return self.title_en

    @property
    def image_src(self) -> str:
        if self.image:
            return self.image.url
        return self.image_url


class NewsCategory(models.TextChoices):
    NEWS = "news", "News"
    ANNOUNCEMENT = "announcement", "Announcement"
    NOTICE = "notice", "Notice"
    ADMISSION = "admission", "Admission notice"
    HOLIDAY = "holiday", "Holiday notice"
    EXAM = "exam", "Examination notice"
    UPDATE = "update", "Important update"


class NewsPost(BilingualMixin, models.Model):
    slug = models.SlugField(unique=True)
    title_en = models.CharField(max_length=220)
    title_bn = models.CharField(max_length=220)
    title_ar = models.CharField(max_length=220, blank=True)
    category = models.CharField(max_length=20, choices=NewsCategory.choices)
    description_en = models.TextField()
    description_bn = models.TextField()
    description_ar = models.TextField(blank=True)
    featured_image = models.ImageField(upload_to="news/", blank=True)
    featured_image_url = models.URLField(blank=True)
    published_at = models.DateTimeField()
    is_published = models.BooleanField(default=True)
    is_important = models.BooleanField(default=False)

    class Meta:
        ordering = ["-published_at"]
        indexes = [
            models.Index(fields=["is_published", "-published_at"], name="news_published_date"),
            models.Index(
                fields=["is_published", "is_important", "-published_at"],
                name="news_notices",
            ),
            models.Index(fields=["is_published", "category"], name="news_published_category"),
        ]

    def __str__(self) -> str:
        return self.title_en

    @property
    def image_src(self) -> str:
        if self.featured_image:
            return self.featured_image.url
        return self.featured_image_url


class GalleryCategory(models.TextChoices):
    ACTIVITIES = "activities", "School activities"
    EVENTS = "events", "Events"
    CLASSROOM = "classroom", "Classroom activities"
    CULTURAL = "cultural", "Cultural programs"
    SPORTS = "sports", "Sports"
    ISLAMIC = "islamic", "Islamic/Qur'anic activities"
    CAMPUS = "campus", "Campus photos"


class GalleryAlbum(BilingualMixin, models.Model):
    slug = models.SlugField(unique=True)
    title_en = models.CharField(max_length=180)
    title_bn = models.CharField(max_length=180)
    title_ar = models.CharField(max_length=180, blank=True)
    category = models.CharField(max_length=20, choices=GalleryCategory.choices)
    description_en = models.TextField(blank=True)
    description_bn = models.TextField(blank=True)
    description_ar = models.TextField(blank=True)
    cover_image = models.ImageField(upload_to="gallery/", blank=True)
    cover_image_url = models.URLField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "-id"]
        indexes = [
            models.Index(fields=["category", "order"], name="album_category_order"),
        ]

    def __str__(self) -> str:
        return self.title_en

    @property
    def cover_image_src(self) -> str:
        if self.cover_image:
            return self.cover_image.url
        return self.cover_image_url


class GalleryImage(BilingualMixin, models.Model):
    album = models.ForeignKey(
        GalleryAlbum, on_delete=models.CASCADE, related_name="images"
    )
    image = models.ImageField(upload_to="gallery/", blank=True)
    image_url = models.URLField(blank=True)
    caption_en = models.CharField(max_length=200, blank=True)
    caption_bn = models.CharField(max_length=200, blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self) -> str:
        return self.caption_en or f"Image {self.pk}"

    @property
    def image_src(self) -> str:
        if self.image:
            return self.image.url
        return self.image_url


class ContactMessage(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=40, blank=True)
    subject = models.CharField(max_length=180)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"{self.name} — {self.subject}"
