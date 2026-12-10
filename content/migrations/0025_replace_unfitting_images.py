from pathlib import Path

from django.core.files.base import ContentFile
from django.db import migrations

NASHEED = "/home/cultural/cultural-nasheed.jpg"


def replace_images(apps, schema_editor):
    PageBlock = apps.get_model("content", "PageBlock")
    PageBlock.objects.filter(slug="cultural-music").update(image="", image_url=NASHEED)

    NewsPost = apps.get_model("content", "NewsPost")
    post = NewsPost.objects.filter(slug="admission-2026-open").first()
    if post is None:
        return
    src = Path(__file__).resolve().parent / "images" / "admission-classroom-boys.jpg"
    post.featured_image.save(
        "admission-classroom-boys.jpg",
        ContentFile(src.read_bytes()),
        save=False,
    )
    post.featured_image_url = ""
    post.save(update_fields=["featured_image", "featured_image_url"])


class Migration(migrations.Migration):

    dependencies = [
        ("content", "0024_arabic_stats_and_notices"),
    ]

    operations = [
        migrations.RunPython(replace_images, migrations.RunPython.noop),
    ]
