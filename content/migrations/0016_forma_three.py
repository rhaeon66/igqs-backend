from django.db import migrations, models


def apply_brochure(apps, schema_editor):
    from content.narrative_copy import apply_forma3

    apply_forma3(apps, schema_editor)


class Migration(migrations.Migration):

    dependencies = [
        ("content", "0015_forma_two"),
    ]

    operations = [
        migrations.AddField(
            model_name="homecontent",
            name="child_gain_ar",
            field=models.TextField(blank=True),
        ),
        migrations.AddField(
            model_name="homecontent",
            name="holistic_ar",
            field=models.TextField(blank=True),
        ),
        migrations.AddField(
            model_name="homecontent",
            name="admission_procedures_ar",
            field=models.TextField(blank=True),
        ),
        migrations.AddField(
            model_name="homecontent",
            name="tuition_ar",
            field=models.TextField(blank=True),
        ),
        migrations.RunPython(apply_brochure, migrations.RunPython.noop),
    ]
