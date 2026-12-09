from django.db import migrations


def apply_brochure(apps, schema_editor):
    from content.narrative_copy import apply_forma5

    apply_forma5(apps, schema_editor)


class Migration(migrations.Migration):

    dependencies = [
        ("content", "0017_forma_four"),
    ]

    operations = [
        migrations.RunPython(apply_brochure, migrations.RunPython.noop),
    ]
