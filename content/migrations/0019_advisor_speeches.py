from django.db import migrations, models


def apply_brochure(apps, schema_editor):
    from content.narrative_copy import apply_speeches

    apply_speeches(apps, schema_editor)


class Migration(migrations.Migration):

    dependencies = [
        ("content", "0018_forma_five"),
    ]

    operations = [
        migrations.AddField(
            model_name="leader",
            name="name_ar",
            field=models.CharField(blank=True, max_length=120),
        ),
        migrations.AddField(
            model_name="leader",
            name="role_ar",
            field=models.CharField(blank=True, max_length=400),
        ),
        migrations.AddField(
            model_name="leader",
            name="bio_ar",
            field=models.TextField(blank=True),
        ),
        migrations.RunPython(apply_brochure, migrations.RunPython.noop),
    ]
