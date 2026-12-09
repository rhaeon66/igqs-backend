from django.db import migrations, models


def apply_narrative(apps, schema_editor):
    from content.narrative_copy import apply

    apply(apps, schema_editor)


class Migration(migrations.Migration):

    dependencies = [
        ("content", "0014_brochure_pages"),
    ]

    operations = [
        migrations.AddField(
            model_name="homecontent",
            name="dreams_ar",
            field=models.TextField(blank=True),
        ),
        migrations.AddField(
            model_name="whychooseitem",
            name="title_ar",
            field=models.CharField(blank=True, max_length=150),
        ),
        migrations.AddField(
            model_name="whychooseitem",
            name="description_ar",
            field=models.TextField(blank=True),
        ),
        migrations.RunPython(apply_narrative, migrations.RunPython.noop),
    ]
