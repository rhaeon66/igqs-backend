from django.urls import include, path
from rest_framework.routers import DefaultRouter

from admissions.api.staff.fees import AdmissionFeeViewSet, PaymentMethodViewSet
from content.api.public import views
from content.api.staff import views as staff_views

router = DefaultRouter()
router.register("staff/hero-slides", staff_views.HeroSlideViewSet, basename="staff-hero-slides")
router.register("staff/sections", staff_views.HomeSectionViewSet, basename="staff-sections")
router.register("staff/section-images", staff_views.SectionImageViewSet, basename="staff-section-images")
router.register("staff/blocks", staff_views.PageBlockViewSet, basename="staff-blocks")
router.register("staff/highlights", staff_views.HomeStatViewSet, basename="staff-highlights")
router.register("staff/why-choose", staff_views.WhyChooseViewSet, basename="staff-why-choose")
router.register("staff/testimonials", staff_views.TestimonialViewSet, basename="staff-testimonials")
router.register("staff/leaders", staff_views.LeaderViewSet, basename="staff-leaders")
router.register("staff/facilities", staff_views.FacilityViewSet, basename="staff-facilities")
router.register("staff/grades", staff_views.CurriculumGradeViewSet, basename="staff-grades")
router.register("staff/subjects", staff_views.SubjectViewSet, basename="staff-subjects")
router.register("staff/documents", staff_views.CurriculumDocumentViewSet, basename="staff-documents")
router.register("staff/events", staff_views.EventViewSet, basename="staff-events")
router.register("staff/news", staff_views.NewsViewSet, basename="staff-news")
router.register("staff/albums", staff_views.GalleryAlbumViewSet, basename="staff-albums")
router.register("staff/images", staff_views.GalleryImageViewSet, basename="staff-images")
router.register("staff/fees", AdmissionFeeViewSet, basename="staff-fees")
router.register("staff/methods", PaymentMethodViewSet, basename="staff-methods")
router.register("staff/messages", staff_views.ContactMessageViewSet, basename="staff-messages")

urlpatterns = [
    path("site/", views.SiteSettingsView.as_view()),
    path("home/", views.HomeView.as_view()),
    path("about/", views.AboutView.as_view()),
    path("curriculum/", views.CurriculumView.as_view()),
    path("curriculum/instruction/", views.CurriculumInstructionView.as_view()),
    path("events/", views.EventListView.as_view()),
    path("events/<slug:slug>/", views.EventDetailView.as_view()),
    path("news/", views.NewsListView.as_view()),
    path("news/<slug:slug>/", views.NewsDetailView.as_view()),
    path("gallery/", views.GalleryView.as_view()),
    path("contact/", views.ContactCreateView.as_view()),
    path("section-images/", views.SectionImageListView.as_view()),
    path("staff/site/", staff_views.StaffSiteView.as_view()),
    path("staff/home/", staff_views.StaffHomeView.as_view()),
    path("staff/about/", staff_views.StaffAboutView.as_view()),
    path("staff/meta/", staff_views.StaffCmsMetaView.as_view()),
    path("", include(router.urls)),
]
