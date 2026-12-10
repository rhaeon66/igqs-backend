"""Homepage cards that used to be fixed in the frontend.

Seeded once so staff can edit the same wording, and replace or remove each
photo, without the public page changing until they do.
"""


def _row(
    slug,
    section,
    order,
    bn,
    en,
    ar,
    *,
    title=False,
    body=True,
    image="",
    icon="",
):
    row = {
        "page": "home",
        "section": section,
        "slug": slug,
        "order": order,
        "image_url": image,
        "icon": icon,
        "title_bn": "",
        "title_en": "",
        "title_ar": "",
        "body_bn": "",
        "body_en": "",
        "body_ar": "",
    }
    if title:
        row["title_bn"], row["title_en"], row["title_ar"] = bn, en, ar
    if body:
        row["body_bn"], row["body_en"], row["body_ar"] = bn, en, ar
    return row


def homepage_blocks():
    rows = []

    features = [
        ("feature-cctv", "cctv", "সার্বক্ষণিক সিসি ক্যামেরা দ্বারা মনিটরিং", "CCTV monitoring around the clock", "مراقبة بالكاميرات على مدار الساعة"),
        ("feature-ac", "air-vent", "শীতাতপ নিয়ন্ত্রিত ক্লাসরুম", "Air conditioned classrooms", "فصول مكيفة"),
        ("feature-multimedia", "projector", "ডিজিটাল আইটি বেইজড মাল্টিমিডিয়া ক্লাস রুম", "Digital multimedia classrooms", "فصول رقمية متعددة الوسائط"),
        ("feature-power", "zap", "নিরবিচ্ছিন্ন বিদ্যুৎ ব্যবস্থা", "Uninterrupted power supply", "تيار كهربائي دون انقطاع"),
    ]
    for index, (slug, icon, bn, en, ar) in enumerate(features):
        rows.append(_row(slug, "hero-feature", index, bn, en, ar, title=True, body=False, icon=icon))

    rows.append(
        _row(
            "gain-intro",
            "gain-intro",
            0,
            "আপনার সন্তান \" থ্রি ল্যাঙ্গুয়েজেস ফোর স্কিলস বেইজড আইডিয়াল গ্লোবাল কোরআনিক স্কুল \" থেকে কি পাচ্ছে?",
            "What is your child gaining from the \"Three Languages, Four Skills-based Ideal Global Quranic School\"?",
            "ما الذي يكتسبه طفلك من \"المدرسة القرآنية العالمية المثالية القائمة على ثلاث لغات وأربع مهارات\"؟",
        )
    )

    gain = [
        (
            "gain-languages",
            "থ্রি ল্যাঙ্গুয়েজেস কারিকুলাম",
            "Three Languages Curriculum",
            "منهج اللغات الثلاث",
            "মাতৃভাষা বাংলা, আন্তর্জাতিক ভাষা ইংরেজি এর পাশাপাশি কোরআনের ভাষা আরবির উপর সমান পারদর্শিতা অর্জন।",
            "Achieving equal proficiency in one's mother tongue (Bengali), the international language (English), and the language of the Quran (Arabic).",
            "تحقيق كفاءة متساوية في اللغة الأم (البنغالية)، واللغة الدولية (الإنجليزية)، ولغة القرآن (العربية).",
        ),
        (
            "gain-skills",
            "ফোর স্কিলস",
            "Four Skills",
            "المهارات الأربع",
            "শোনা, বলা, পড়া ও লেখা। এই চারটি বিষয়ের দক্ষতায় পূর্ণতা অর্জন।",
            "To bring proficiency in the four skills —listening, speaking, reading, and writing to full maturity.",
            "الاستماع، والتحدث، والقراءة، والكتابة. الارتقاء بالكفاءة في هذه المجالات الأربعة إلى مرحلة النضج الكامل.",
        ),
        (
            "gain-care",
            "কেয়ারিং সেবা",
            "Caring service",
            "خدمة الرعاية",
            "শারীরিক ও মানসিক বিকাশে শিশু মনোবিজ্ঞানী, খাদ্য ও পুষ্টি বিশেষজ্ঞ এবং চিকিৎসক কর্তৃক সেবা প্রদান।",
            "Services provided by child psychologists, food and nutrition experts, and physicians to support physical and mental development.",
            "خدمات يقدمها أخصائيو علم نفس الأطفال، وخبراء الغذاء والتغذية، والأطباء لدعم النمو البدني والعقلي.",
        ),
        (
            "gain-hifz",
            "হিফযুল কোরআন",
            "Hifzul Quran",
            "حفظ القرآن",
            "কেজি ও স্ট্যান্ডার্ড ওয়ান থেকে প্রি-হিফজ তথা নাযরা সম্পূর্ণ করে দ্বিতীয় শ্রেণি বা স্ট্যান্ডার্ড টু থেকে হিফযুল কোরআন কার্যক্রম শুরু। পঞ্চম শ্রেণি বা স্ট্যান্ডার্ড ফাইভ থেকে ষষ্ঠ শ্রেণি বা স্ট্যান্ডার্ড সিক্স পর্যন্ত সময়কালে বাংলা ও ইংরেজি উভয় ভার্সনে, বাংলা ও ইংরেজিতে অর্থসহ পবিত্র কুরআনুল কারীমের হিফয সম্পন্ন করুন।",
            "The Hifzul Quran (Quran memorization) program begins in Grade 2 (Standard 2), following the completion of foundational studies—ranging from Pre-Play/Kindergarten through Grade 1 (Standard 1)—which include Pre-Hifz (preparatory Quranic studies) and Nazra (recitation of the Quran). By the end of the period spanning Grade 5 (Standard 5) to Grade 6 (Standard 6), students complete the memorization of the Holy Quran, including an understanding of its meaning.",
            "يبدأ برنامج حفظ القرآن في الصف الثاني، بعد إتمام المراحل التأسيسية من مرحلة ما قبل الروضة وحتى الصف الأول، والتي تشمل دراسات تمهيدية للحفظ وقراءة القرآن (النظرة). وبحلول نهاية الفترة الممتدة من الصف الخامس إلى الصف السادس، يتم الطلاب حفظ القرآن الكريم مع استيعاب معانيه، في النسختين البنغالية والإنجليزية.",
        ),
        (
            "gain-curriculum",
            "কারিকুলাম ও ভার্সন",
            "Curriculum and version",
            "المنهج والنسخة",
            "ন্যাশনাল কারিকুলাম ইংলিশ ভার্সন অধ্যয়নের মাধ্যমে আন্তর্জাতিক ভাষা জানার পাশাপাশি জাতীয় ঐতিহ্য ও মূল্যবোধ সংরক্ষণ।",
            "By studying the English version of the National Curriculum, students can learn international languages and preserve national traditions and values.",
            "من خلال دراسة النسخة الإنجليزية من المنهج الوطني، يمكن للطلاب تعلم لغة دولية والحفاظ على التقاليد والقيم الوطنية.",
        ),
        (
            "gain-culture",
            "সাংস্কৃতিক চর্চা",
            "Cultural practice",
            "الممارسة الثقافية",
            "সাংস্কৃতিক প্রতিভা বিকাশে তারতিল ও হদরসহ কেরাতুল কোরআন, ইসলামিক সংগীত, অভিনয় ও আবৃত্তিসহ বিভিন্ন ইভেন্টে প্রশিক্ষণ গ্রহণের মাধ্যমে নিজেকে বিকশিত করার সুযোগ।",
            "An opportunity for self-development through training in various fields—such as the recitation of the Holy Quran (including tartil and hadr), Islamic music, acting, and elocution—to foster one's cultural talents.",
            "فرصة لتطوير الذات من خلال التدريب في مجالات متنوعة، مثل تلاوة القرآن الكريم بالترتيل والحدر، والموسيقى الإسلامية، والتمثيل، والإلقاء، وذلك بهدف تنمية المواهب الثقافية.",
        ),
        (
            "gain-activities",
            "শারীরিক ও সাংস্কৃতিক কার্যক্রম",
            "Physical and cultural activities",
            "الأنشطة البدنية والثقافية",
            "নিয়মিত প্যারেড, ইনডোর গেমস এবং বার্ষিক ক্রীড়া ও সাংস্কৃতিক প্রতিযোগিতার মতো কার্যকলাপ। এগুলো শারীরিক প্রশিক্ষণ ও সুস্বাস্থ্য গড়ে তুলতে সহায়তা করে।",
            "Activities such as regular parades, indoor games, and annual sports and cultural competitions—furthermore, these contribute to physical training and the development of good health.",
            "أنشطة مثل العروض المنتظمة، والألعاب الداخلية، والمسابقات الرياضية والثقافية السنوية. وهي تسهم في التدريب البدني وتعزيز الصحة الجيدة.",
        ),
        (
            "gain-sports",
            "খেলাধুলা",
            "Sports",
            "الرياضة",
            "উপযুক্ত পরিবেশে ফুটবল, ক্রিকেট, ব্যাডমিন্টন ও সাঁতারসহ বিভিন্ন খেলাধুলার বিশেষ প্রশিক্ষণ প্রদান করা।",
            "To provide specialized training in various sports—including football, cricket, badminton, and swimming—within a suitable environment.",
            "توفير تدريب متخصص في رياضات متنوعة، بما في ذلك كرة القدم والكريكيت والريشة الطائرة والسباحة، ضمن بيئة ملائمة.",
        ),
        (
            "gain-cultural-skill",
            "সাংস্কৃতিক দক্ষতা",
            "Cultural skill",
            "المهارة الثقافية",
            "একাধিক টিভি চ্যানেলের মাধ্যমে সাংস্কৃতিক ক্ষেত্রে নিজ দক্ষতা প্রদর্শন।",
            "Demonstrating one's skills in the cultural sphere through various TV channels.",
            "إبراز مهارات المرء في المجال الثقافي عبر قنوات تلفزيونية متنوعة.",
        ),
    ]
    for index, (slug, bn_t, en_t, ar_t, bn, en, ar) in enumerate(gain):
        row = _row(slug, "gain", index, bn, en, ar, title=False, body=True)
        row["title_bn"], row["title_en"], row["title_ar"] = bn_t, en_t, ar_t
        rows.append(row)

    rows.append(
        _row(
            "holistic-intro",
            "holistic-intro",
            0,
            "কো-কারিকুলাম কার্যক্রম: স্কুলে থাকবে কালচারাল সেকশন এর অধীনে নিম্নোক্ত বিষয়সমূহ-",
            "Co-curricular activities: The school will offer the following courses under the cultural section.",
            "الأنشطة الموازية للمنهج الدراسي: ستقدم المدرسة المقررات التالية ضمن القسم الثقافي.",
        )
    )

    cultural = [
        ("cultural-qiraat", "/home/cultural/cultural-qiraat.jpg", "হদর ও তারতিলসহ বিশুদ্ধ কিরাত প্রশিক্ষণ", "Training in authentic Quranic recitation (Tilawat) and Qira'at, incorporating Hadr (rapid recitation) and Tartil (measured, rhythmic recitation).", "التدريب على التلاوة القرآنية الأصيلة والقراءات، مع تضمين أسلوبي الحدر (التلاوة السريعة) والترتيل (التلاوة المتأنية ذات الإيقاع المنتظم)."),
        ("cultural-music", "/home/cultural/cultural-nasheed.jpg", "ইসলামিক সংগীত প্রশিক্ষণ", "Islamic Music Training", "التدريب على الموسيقى الإسلامية"),
        ("cultural-calligraphy", "/home/cultural/cultural-calligraphy.jpg", "ড্রয়িং-ক্রাফট (আর্ট চারুলিপি)", "Drawing & Craft: Art & Calligraphy", "الرسم والأعمال اليدوية: الفن والخط"),
        ("cultural-recitation", "/home/cultural/cultural-recitation.jpg", "আবৃত্তি ও উপস্থাপনা", "Recitation & Presentation", "الإلقاء والعرض"),
        ("cultural-acting", "/home/cultural/cultural-acting.jpg", "অভিনয় প্রশিক্ষণ", "Acting Training", "تدريب على التمثيل"),
        ("cultural-news", "/home/cultural/cultural-news.jpg", "সংবাদ পাঠ ও উপস্থাপনা", "News Reading and Presentation", "قراءة الأخبار وتقديمها"),
        ("cultural-journalism", "/home/cultural/cultural-journalism.jpg", "সাংবাদিকতা ও স্পট রিপোর্টিং", "Journalism and Spot Reporting", "الصحافة والتغطية الميدانية"),
    ]
    for index, (slug, image, bn, en, ar) in enumerate(cultural):
        rows.append(_row(slug, "holistic", index, bn, en, ar, title=True, body=False, image=image))

    benefits = [
        ("benefit-library", "অত্যাধুনিক পাঠাগারের সুবিধা।", "Facilities of a state-of-the-art library.", "مرافق لمكتبة متطورة للغاية."),
        ("benefit-health", "নিয়মিত হেলথ চেক-আপ।", "Regular health check-up.", "فحص صحي دوري."),
        ("benefit-tests", "সাপ্তাহিক ও মাসিক পরীক্ষা — পাঠ মূল্যায়ন।", "System for assessing learning through weekly and monthly tests.", "نظام لتقييم التعلم من خلال اختبارات أسبوعية وشهرية."),
        ("benefit-meeting", "শিক্ষক অভিভাবক মতবিনিময় সভা।", "Teacher-Parent Consultation Meeting.", "اجتماع تشاوري بين المعلم وأولياء الأمور."),
        ("benefit-council", "জাতীয় ও আন্তর্জাতিক শিক্ষাবিদদের সমন্বয়ে একাডেমিক কাউন্সিল।", "Academic Council comprising national and international education experts.", "مجلس أكاديمي يضم خبراء تربويين من داخل البلاد وخارجها."),
        ("benefit-size", "আন্তর্জাতিক শিক্ষানীতি অনুসরণে প্রতি শ্রেণি/শাখাতে শিক্ষার্থীর সংখ্যা অনূর্ধ্ব ৩০।", "In line with international educational policy, the number of students in each class/section shall not exceed 30.", "تماشيًا مع السياسة التعليمية الدولية، يجب ألا يتجاوز عدد الطلاب في كل صف/شعبة ٣٠ طالبًا."),
    ]
    for index, (slug, bn, en, ar) in enumerate(benefits):
        rows.append(_row(slug, "benefit", index, bn, en, ar, title=True, body=True))

    tests = [
        ("admission-test-1", "প্রি-প্লে গ্রুপ থেকে কে-জি: শুধুমাত্র মৌখিক পরীক্ষা দ্বারাই ভর্তির জন্য শিক্ষার্থীরা নির্বাচিত হবেন।", "Pre-play group to KG: Admission will be based solely on an oral assessment.", "من مرحلة ما قبل الروضة حتى الروضة: يعتمد القبول حصرًا على تقييم شفهي."),
        ("admission-test-2", "স্ট্যান্ডার্ড ওয়ান থেকে স্ট্যান্ডার্ড থ্রি: উভয় ভার্সনে লিখিত পরীক্ষার মাধ্যমে ভর্তির জন্য নির্বাচিত হবেন।", "Standard 1 to Standard 3: Admission for both versions will be based on a written examination.", "من الصف الأول إلى الصف الثالث: يعتمد القبول في كلا المسارين على اختبار تحريري."),
        ("admission-test-3", "শুধুমাত্র লিখিত পরীক্ষায় উত্তীর্ণ শিক্ষার্থীদের ভাইবা বা মৌখিক পরীক্ষার জন্য ডাকা হবে।", "Only those students who pass the written examination will be called for an oral interview (viva).", "يُستدعى للمقابلة الشفهية فقط الطلاب الذين يجتازون الاختبار التحريري."),
    ]
    for index, (slug, bn, en, ar) in enumerate(tests):
        rows.append(_row(slug, "admission-test", index, bn, en, ar, title=True, body=True))

    rows.append(
        _row(
            "admission-lead",
            "admission-lead",
            0,
            "সংযুক্তি: ভর্তি ফরমের সাথে যেসব তথ্যগুলো অফিসে জমা দিতে হবে।",
            "Attachment: Information to be submitted to the office along with the admission form.",
            "مرفق: المعلومات التي تُقدَّم إلى المكتب مع استمارة القبول.",
        )
    )
    docs = [
        ("admission-doc-1", "শিক্ষার্থীদের জন্য সনদ/টিকা কার্ড।", "Student's birth certificate / vaccination card.", "شهادة ميلاد الطالب / بطاقة التطعيمات."),
        ("admission-doc-2", "দুই কপি রঙিন পাসপোর্ট সাইজের ছবি (ইউনিফর্ম পরিহিত)।", "Two copies of a color passport-sized photograph (in uniform).", "نسختان من صورة شخصية ملونة بحجم جواز السفر (بالزي المدرسي)."),
        ("admission-doc-3", "মা-বাবা / অভিভাবক/লোকাল অভিভাবক এর জাতীয় পরিচয় পত্র (ফটোকপি) ২ কপি। পাসপোর্ট সাইজ ছবি (মায়েদের ক্ষেত্রে অবশ্যই মুখ ঢাকা অবস্থায় ছবি দিতে হবে)।", "National ID card of the parent(s) / guardian / local guardian (photocopy).", "صورة ضوئية من بطاقة الهوية الوطنية للوالد (أو الوالدين) / ولي الأمر / الوصي المحلي."),
        ("admission-doc-4", "মার্কশিট ও TC (প্রযোজ্য হলে)।", "Mark sheet and TC (Transfer Certificate) (if applicable).", "كشف الدرجات وشهادة الانتقال (في حال توفرها)."),
    ]
    for index, (slug, bn, en, ar) in enumerate(docs):
        rows.append(_row(slug, "admission-doc", index, bn, en, ar, title=True, body=True))

    tuition = [
        ("tuition-1", "শিক্ষার্থীদের মাসিক বেতন প্রতি চলতি মাসের এক থেকে সাত তারিখের মধ্যে পরিশোধযোগ্য।", "Students' monthly tuition fees are payable between the 1st and the 7th of the current month.", "تُستحق الرسوم الدراسية الشهرية للطلاب في الفترة ما بين اليوم الأول واليوم السابع من الشهر الجاري."),
        ("tuition-2", "উক্ত সময়ের মধ্যে পরিশোধ করতে না পারলে কর্তৃপক্ষকে যথাযথ নিয়মে অবহিত করে যৌক্তিক সময়ের মধ্যে পরিশোধ করবেন, ইনশাআল্লাহ।", "If payment cannot be made within the specified timeframe, you must notify the authorities in accordance with the prescribed procedure and make the payment within a reasonable period.", "إذا تعذّر إجراء الدفع خلال الإطار الزمني المحدد، فيجب عليك إخطار السلطات وفقًا للإجراءات المقررة، وإتمام عملية الدفع خلال فترة زمنية معقولة."),
    ]
    for index, (slug, bn, en, ar) in enumerate(tuition):
        rows.append(_row(slug, "tuition-note", index, bn, en, ar))

    rows.append(
        _row(
            "admission-subjects",
            "admission-subjects",
            0,
            "ভর্তি পরীক্ষার বিষয়বস্তু: ইংরেজি, আরবি, বাংলা, গণিত ও অন্যান্য।",
            "Admission Test Content: English, Arabic, Bengali, Mathematics, and others.",
            "محتوى اختبار القبول: اللغة الإنجليزية، اللغة العربية، اللغة البنغالية، الرياضيات، ومواد أخرى.",
        )
    )

    software = [
        ("feature-profile", "user", "স্টুডেন্ট প্রোফাইল", "Student Profile", "ملف الطالب"),
        ("feature-attendance", "calendar-check", "অ্যাটেনডেন্স", "Attendance", "الحضور"),
        ("feature-routine", "calendar-days", "ক্লাস রুটিন", "Class Routine", "الجدول الدراسي"),
        ("feature-syllabus", "book-open", "সিলেবাস", "Syllabus", "المنهج"),
        ("feature-notices", "bell", "নোটিশ এন্ড ইভেন্ট", "Notices and Events", "الإعلانات والفعاليات"),
        ("feature-fees", "wallet", "ফিস", "Fees", "الرسوم"),
        ("feature-payment", "credit-card", "অনলাইন পেমেন্ট", "Online Payment", "الدفع الإلكتروني"),
        ("feature-exam", "clipboard-list", "এক্সাম শিডিউল", "Exam Schedule", "جدول الامتحانات"),
        ("feature-results", "award", "রেজাল্ট", "Results", "النتائج"),
        ("feature-notes", "notebook-pen", "ক্লাস নোট", "Class Notes", "الملاحظات الدراسية"),
    ]
    for index, (slug, icon, bn, en, ar) in enumerate(software):
        rows.append(_row(slug, "student-feature", index, bn, en, ar, title=True, body=False, icon=icon))

    calendar = _row(
        "academic-calendar",
        "calendar",
        0,
        "জানুয়ারি হতে ডিসেম্বর মাস হবে শিক্ষা বর্ষ। পুরো বছরটাকে নিয়মিত ক্লাস, পরীক্ষা, ছুটি ও বিভিন্ন দিবসে বিভক্ত করে একাডেমিক ক্যালেন্ডার ও ডায়েরি প্রণয়ন করা হয়।",
        "The academic year spans from January to December. An academic calendar and a diary are prepared, with the entire year structured to include regular classes, examinations, holidays, and the observance of various special days.",
        "تمتد السنة الدراسية من شهر يناير إلى شهر ديسمبر. ويتم إعداد تقويم دراسي وجدول زمني، حيث يُنظَّم العام بأكمله ليشمل الحصص الدراسية المنتظمة، والامتحانات، والعطل، وإحياء المناسبات الخاصة المختلفة.",
    )
    calendar["title_bn"] = "শিক্ষাবর্ষ ও একাডেমিক ক্যালেন্ডার"
    calendar["title_en"] = "Academic Year and Academic Calendar"
    calendar["title_ar"] = "السنة الدراسية والتقويم الدراسي"
    rows.append(calendar)

    titles = _row(
        "tuition-title",
        "tuition-title",
        0,
        "শিক্ষার্থীদের মাসিক বেতন সংক্রান্ত",
        "Monthly tuition fees for students",
        "الرسوم الدراسية الشهرية للطلاب",
        title=True,
        body=False,
    )
    rows.append(titles)
    rows.append(
        _row(
            "software-title",
            "software-title",
            0,
            "স্কুল ম্যানেজমেন্ট সফটওয়্যার",
            "School Management Software",
            "برنامج إدارة المدارس",
            title=True,
            body=False,
        )
    )
    for row in rows:
        if not row["title_en"]:
            row["title_bn"] = row["body_bn"][:400]
            row["title_en"] = row["body_en"][:400]
            row["title_ar"] = row["body_ar"][:400]
    return rows


def seed_page_blocks(apps, schema_editor):
    PageBlock = apps.get_model("content", "PageBlock")
    for row in homepage_blocks():
        slug = row["slug"]
        defaults = {key: value for key, value in row.items() if key != "slug"}
        PageBlock.objects.update_or_create(slug=slug, defaults=defaults)
