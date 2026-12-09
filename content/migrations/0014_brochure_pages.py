from django.db import migrations


def apply_narrative(apps, schema_editor):
    from content.narrative_copy import apply

    apply(apps, schema_editor)


class Migration(migrations.Migration):

    dependencies = [
        ("content", "0013_arabic_narrative"),
    ]

    operations = [
        migrations.RunPython(apply_narrative, migrations.RunPython.noop),
    ]
