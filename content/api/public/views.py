from django.utils import timezone
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.throttling import ScopedRateThrottle
from rest_framework.views import APIView

from content.models import (
    AboutPage,
    CurriculumGrade,
    Event,
    Facility,
    GalleryAlbum,
    HeroSlide,
    HomeContent,
    HomeSection,
    HomeStat,
    PageBlock,
    SectionImage,
    Leader,
    NewsPost,
    PersonPanel,
    SiteSettings,
    Testimonial,
    WhyChooseItem,
)
from content.api.public.serializers import (
    AboutPageSerializer,
    ContactMessageSerializer,
    CurriculumGradeSerializer,
    EventDetailSerializer,
    EventListSerializer,
    FacilitySerializer,
    GalleryAlbumSerializer,
    HomeContentSerializer,
    HomeSectionSerializer,
    HomeStatSerializer,
    PageBlockSerializer,
    LeaderSerializer,
    copy_of,
    lang_of,
    loc,
    NewsDetailSerializer,
    NewsListSerializer,
    SiteSettingsSerializer,
    TestimonialSerializer,
    WhyChooseSerializer,
    abs_url,
    media_or_static,
)


def section_image_map(request, page: str) -> dict:
    found = {}
    for row in SectionImage.objects.filter(page=page):
        src = media_or_static(request, row.image_src)
        if src:
            found[row.key] = src
    return found


def page_blocks(request) -> dict:
    grouped: dict = {}
    for row in PageBlock.objects.all():
        grouped.setdefault(row.section, []).append(
            PageBlockSerializer(row, context=ctx(request)).data
        )
    return grouped


def ctx(request):
    return {"request": request}


class SiteSettingsView(APIView):
    def get(self, request):
        obj = SiteSettings.objects.order_by("id").first()
        if not obj:
            return Response({}, status=status.HTTP_404_NOT_FOUND)
        return Response(SiteSettingsSerializer(obj, context=ctx(request)).data)


class HomeView(APIView):
    def get(self, request):
        home = HomeContent.objects.order_by("id").first()
        now = timezone.now()
        events = Event.objects.filter(is_published=True, start_at__gte=now)[:3]
        news = NewsPost.objects.filter(is_published=True)[:4]
        notices = NewsPost.objects.filter(is_published=True, is_important=True)[:5]
        gallery = GalleryAlbum.objects.prefetch_related("images")[:4]
        empty_home = {
            "hero_title": "",
            "hero_subtitle": "",
            "hero_image_url": "",
            "welcome": "",
            "about_preview": "",
            "principal_name": "",
            "principal_title": "",
            "principal_message": "",
            "principal_photo_url": "",
            "chairman_name": "",
            "chairman_title": "",
            "chairman_message": "",
            "chairman_photo_url": "",
            "goals": "",
            "beacon": "",
            "dreams": "",
            "child_gain": "",
            "holistic": "",
            "admission_procedures": "",
            "tuition": "",
            "uniform": "",
        }
        slides = [
            abs_url(request, slide.image.url)
            for slide in HeroSlide.objects.all()
            if slide.image
        ]
        return Response(
            {
                "home": (
                    HomeContentSerializer(home, context=ctx(request)).data
                    if home
                    else empty_home
                ),
                "hero_images": slides,
                "sections": HomeSectionSerializer(
                    HomeSection.objects.all(), many=True, context=ctx(request)
                ).data,
                "highlights": HomeStatSerializer(
                    HomeStat.objects.all(), many=True, context=ctx(request)
                ).data,
                "why_choose": WhyChooseSerializer(
                    WhyChooseItem.objects.all(), many=True, context=ctx(request)
                ).data,
                "testimonials": TestimonialSerializer(
                    Testimonial.objects.all(), many=True, context=ctx(request)
                ).data,
                "upcoming_events": EventListSerializer(
                    events, many=True, context=ctx(request)
                ).data,
                "latest_news": NewsListSerializer(
                    news, many=True, context=ctx(request)
                ).data,
                "notices": NewsListSerializer(
                    notices, many=True, context=ctx(request)
                ).data,
                "gallery": GalleryAlbumSerializer(
                    gallery, many=True, context=ctx(request)
                ).data,
                "curriculum_highlights": CurriculumGradeSerializer(
                    CurriculumGrade.objects.filter(listed_on_curriculum=True).prefetch_related(
                        "subjects", "documents"
                    ),
                    many=True,
                    context=ctx(request),
                ).data,
                "section_images": section_image_map(request, "home"),
                "blocks": page_blocks(request),
            }
        )


class AboutView(APIView):
    def get(self, request):
        about = AboutPage.objects.order_by("id").first()
        if not about:
            return Response({}, status=status.HTTP_404_NOT_FOUND)
        context = ctx(request)
        about_data = AboutPageSerializer(about, context=context).data
        home = HomeContent.objects.order_by("id").first()
        about_data["chairman_message"] = (
            loc(home, "chairman_message", lang_of(context)) if home else ""
        )
        about_data["chairman_message_texts"] = (
            copy_of(home, "chairman_message") if home else {"bn": "", "en": "", "ar": ""}
        )
        return Response(
            {
                "about": about_data,
                "leadership": LeaderSerializer(
                    Leader.objects.all(), many=True, context=context
                ).data,
                "facilities": FacilitySerializer(
                    Facility.objects.all(), many=True, context=ctx(request)
                ).data,
                "section_images": section_image_map(request, "about"),
            }
        )


class SectionImageListView(APIView):
    def get(self, request):
        page = request.query_params.get("page") or ""
        if not page:
            return Response({})
        return Response(section_image_map(request, page))


class CurriculumInstructionView(APIView):
    def get(self, request):
        teachers = Leader.objects.filter(panel=PersonPanel.TEACHER)
        return Response(LeaderSerializer(teachers, many=True, context=ctx(request)).data)


class CurriculumView(APIView):
    def get(self, request):
        grades = CurriculumGrade.objects.filter(listed_on_curriculum=True).prefetch_related(
            "subjects", "documents"
        )
        return Response(
            CurriculumGradeSerializer(grades, many=True, context=ctx(request)).data
        )


class EventListView(generics.ListAPIView):
    serializer_class = EventListSerializer

    def get_queryset(self):
        return Event.objects.filter(is_published=True)

    def list(self, request, *args, **kwargs):
        now = timezone.now()
        qs = self.get_queryset()
        upcoming = qs.filter(start_at__gte=now)
        previous = qs.filter(start_at__lt=now)
        return Response(
            {
                "upcoming": EventListSerializer(
                    upcoming, many=True, context=ctx(request)
                ).data,
                "previous": EventListSerializer(
                    previous, many=True, context=ctx(request)
                ).data,
            }
        )


class EventDetailView(generics.RetrieveAPIView):
    serializer_class = EventDetailSerializer
    lookup_field = "slug"
    queryset = Event.objects.filter(is_published=True)


class NewsListView(generics.ListAPIView):
    serializer_class = NewsListSerializer

    def get_queryset(self):
        qs = NewsPost.objects.filter(is_published=True)
        category = self.request.query_params.get("category")
        if category:
            qs = qs.filter(category=category)
        if self.request.query_params.get("important") in {"1", "true"}:
            qs = qs.filter(is_important=True)
        return qs


class NewsDetailView(generics.RetrieveAPIView):
    serializer_class = NewsDetailSerializer
    lookup_field = "slug"
    queryset = NewsPost.objects.filter(is_published=True)


class GalleryView(generics.ListAPIView):
    serializer_class = GalleryAlbumSerializer
    queryset = GalleryAlbum.objects.prefetch_related("images")

    def get_queryset(self):
        qs = super().get_queryset()
        category = self.request.query_params.get("category")
        if category:
            qs = qs.filter(category=category)
        return qs


class ContactCreateView(generics.CreateAPIView):
    serializer_class = ContactMessageSerializer
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = "contact_create"
