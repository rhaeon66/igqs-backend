from django.db import migrations

TITLE_AR = "بجانبك، لنحوّل طفلك كنزًا"
SUBTITLE_AR = "المدرسة القرآنية العالمية المثالية، القائمة على ثلاث لغات وأربع مهارات."


def fill_arabic_hero(apps, schema_editor):
    HomeContent = apps.get_model("content", "HomeContent")
    for row in HomeContent.objects.all():
        changed = []
        if not (row.hero_title_ar or "").strip():
            row.hero_title_ar = TITLE_AR
            changed.append("hero_title_ar")
        if not (row.hero_subtitle_ar or "").strip():
            row.hero_subtitle_ar = SUBTITLE_AR
            changed.append("hero_subtitle_ar")
        if changed:
            row.save(update_fields=changed)


class Migration(migrations.Migration):

    dependencies = [
        ("content", "0022_section_images_and_blocks"),
    ]

    operations = [
        migrations.RunPython(fill_arabic_hero, migrations.RunPython.noop),
    ]
