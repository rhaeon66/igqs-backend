from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("content", "0019_advisor_speeches"),
    ]

    operations = [
        migrations.AddField(
            model_name="sitesettings",
            name="admission_announcement_ar",
            field=models.TextField(blank=True),
        ),
        migrations.AddField(
            model_name="homecontent",
            name="hero_title_ar",
            field=models.CharField(blank=True, max_length=250),
        ),
        migrations.AddField(
            model_name="homecontent",
            name="hero_subtitle_ar",
            field=models.TextField(blank=True),
        ),
        migrations.AddField(
            model_name="homecontent",
            name="welcome_ar",
            field=models.TextField(blank=True),
        ),
        migrations.AddField(
            model_name="homecontent",
            name="about_preview_ar",
            field=models.TextField(blank=True),
        ),
        migrations.AddField(
            model_name="homesection",
            name="title_ar",
            field=models.CharField(blank=True, max_length=200),
        ),
        migrations.AddField(
            model_name="homesection",
            name="description_ar",
            field=models.TextField(blank=True),
        ),
        migrations.AddField(
            model_name="homestat",
            name="label_ar",
            field=models.CharField(blank=True, max_length=80),
        ),
        migrations.AddField(
            model_name="testimonial",
            name="quote_ar",
            field=models.TextField(blank=True),
        ),
        migrations.AddField(
            model_name="facility",
            name="title_ar",
            field=models.CharField(blank=True, max_length=150),
        ),
        migrations.AddField(
            model_name="facility",
            name="description_ar",
            field=models.TextField(blank=True),
        ),
        migrations.AddField(
            model_name="curriculumgrade",
            name="name_ar",
            field=models.CharField(blank=True, max_length=120),
        ),
        migrations.AddField(
            model_name="subject",
            name="name_ar",
            field=models.CharField(blank=True, max_length=150),
        ),
        migrations.AddField(
            model_name="subject",
            name="description_ar",
            field=models.TextField(blank=True),
        ),
        migrations.AddField(
            model_name="curriculumdocument",
            name="title_ar",
            field=models.CharField(blank=True, max_length=200),
        ),
        migrations.AddField(
            model_name="event",
            name="title_ar",
            field=models.CharField(blank=True, max_length=200),
        ),
        migrations.AddField(
            model_name="event",
            name="description_ar",
            field=models.TextField(blank=True),
        ),
        migrations.AddField(
            model_name="newspost",
            name="title_ar",
            field=models.CharField(blank=True, max_length=220),
        ),
        migrations.AddField(
            model_name="newspost",
            name="description_ar",
            field=models.TextField(blank=True),
        ),
        migrations.AddField(
            model_name="galleryalbum",
            name="title_ar",
            field=models.CharField(blank=True, max_length=180),
        ),
        migrations.AddField(
            model_name="galleryalbum",
            name="description_ar",
            field=models.TextField(blank=True),
        ),
    ]
