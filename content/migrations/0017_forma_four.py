from django.db import migrations, models


def apply_brochure(apps, schema_editor):
    from content.narrative_copy import apply_forma4

    apply_forma4(apps, schema_editor)


class Migration(migrations.Migration):

    dependencies = [
        ("content", "0016_forma_three"),
    ]

    operations = [
        migrations.AddField(
            model_name="homecontent",
            name="uniform_ar",
            field=models.TextField(blank=True),
        ),
        migrations.AddField(
            model_name="homecontent",
            name="portal_en",
            field=models.TextField(blank=True),
        ),
        migrations.AddField(
            model_name="homecontent",
            name="portal_bn",
            field=models.TextField(blank=True),
        ),
        migrations.AddField(
            model_name="homecontent",
            name="portal_ar",
            field=models.TextField(blank=True),
        ),
        migrations.AddField(
            model_name="homecontent",
            name="fee_pay_en",
            field=models.TextField(blank=True),
        ),
        migrations.AddField(
            model_name="homecontent",
            name="fee_pay_bn",
            field=models.TextField(blank=True),
        ),
        migrations.AddField(
            model_name="homecontent",
            name="fee_pay_ar",
            field=models.TextField(blank=True),
        ),
        migrations.AddField(
            model_name="curriculumgrade",
            name="description_ar",
            field=models.TextField(blank=True),
        ),
        migrations.RunPython(apply_brochure, migrations.RunPython.noop),
    ]
