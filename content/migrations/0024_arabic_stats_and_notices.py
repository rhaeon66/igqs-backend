from django.db import migrations

STAT_LABELS = {
    "Total Students": "إجمالي الطلاب",
    "Expert Teachers": "معلمون خبراء",
    "Students Of Merit": "طلاب متفوقون",
    "Years Of Experience": "سنوات من الخبرة",
}

NOTICES = {
    "academic-year": (
        "العام الدراسي",
        "يمتد العام الدراسي من يناير إلى ديسمبر. تعد المدرسة تقويمًا دراسيًا ومفكرة. وينقسم العام إلى الحصص المنتظمة والامتحانات والعطل وإحياء الأيام الخاصة.",
    ),
    "admission-procedure": (
        "كيف يُحسم القبول",
        "من مرحلة ما قبل اللعب حتى الروضة: يُختار الطفل بتقييم شفهي فقط.\n\n"
        "من الصف الأول إلى الصف الثالث، في النسختين: يكون الاختيار بامتحان تحريري. ولا يُدعى إلى المقابلة الشفهية إلا من يجتاز الامتحان التحريري.\n\n"
        "اختبار القبول: الإنجليزية، والعربية، والبنغالية، والرياضيات، ومواد أخرى بحسب الحاجة.\n\n"
        "يُرجى إحضار:\n"
        "• شهادة ميلاد الطالب أو بطاقة التطعيم\n"
        "• صورتان شخصيتان ملوّنتان بحجم صورة جواز السفر بالزي المدرسي\n"
        "• صورة من بطاقة الهوية الوطنية للوالد أو الولي أو الوصي المحلي (نسختان)\n"
        "• كشف الدرجات وشهادة الانتقال، إن كان ذلك منطبقًا",
    ),
    "student-uniform": (
        "زي الطلاب",
        "البنون\n"
        "القبعة: قبعة بيضاء قطنية ذات تصميم شبكي\n"
        "القميص: كحلي سادة\n"
        "البنطال: رمادي سادة\n"
        "الحذاء: حذاء رياضي أبيض\n"
        "الجوارب: بيضاء\n"
        "الشتاء: كنزة رمادية أو معطف أمير\n\n"
        "البنات\n"
        "تطبع النشرة عنوانين فوق هذه القائمة: «الصف الثالث» في الإنجليزية، و«من مرحلة ما قبل اللعب حتى الصف الثاني» في البنغالية.\n"
        "الحجاب: كحلي فاتح ممزوج بالرمادي، بالتصميم الذي تحدده المدرسة\n"
        "البرقع: كحلي فاتح بحاشية رمادية\n"
        "السروال: رمادي\n"
        "الحذاء: حذاء رياضي أبيض\n"
        "الجوارب: بيضاء\n"
        "الشتاء: كنزة رمادية أو معطف أمير",
    ),
    "admission-2026-open": (
        "القبول لعام ٢٠٢٦ مفتوح",
        "يمكن لأولياء الأمور التقديم عبر الإنترنت من مجموعة اللعب حتى الصف الأول. يُرجى قراءة ملاحظة الرسوم قبل إرسال الاستمارة.",
    ),
    "eid-holiday-notice": (
        "إعلان عطلة العيد",
        "يُغلق الحرم بمناسبة العيد ويُعاد فتحه في التاريخ الذي يُعلن في الإعلان التالي. يُرجى متابعة هذه الصفحة.",
    ),
}


def fill_arabic(apps, schema_editor):
    HomeStat = apps.get_model("content", "HomeStat")
    for row in HomeStat.objects.all():
        label = STAT_LABELS.get(row.label_en)
        if label and not (row.label_ar or "").strip():
            row.label_ar = label
            row.save(update_fields=["label_ar"])

    NewsPost = apps.get_model("content", "NewsPost")
    for slug, (title, description) in NOTICES.items():
        row = NewsPost.objects.filter(slug=slug).first()
        if row is None:
            continue
        changed = []
        if not (row.title_ar or "").strip():
            row.title_ar = title
            changed.append("title_ar")
        if not (row.description_ar or "").strip():
            row.description_ar = description
            changed.append("description_ar")
        if changed:
            row.save(update_fields=changed)


class Migration(migrations.Migration):

    dependencies = [
        ("content", "0023_arabic_hero_copy"),
    ]

    operations = [
        migrations.RunPython(fill_arabic, migrations.RunPython.noop),
    ]
