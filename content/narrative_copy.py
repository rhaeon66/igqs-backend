"""Brochure copy for the narrative sections, applied once by migration.

Bangla and English already on the site are kept wherever they already say
what the brochure says. English goals gain the opening objective that was
only in Bangla. The principal's message is the full brochure text, which the
shorter site version left out. Arabic is the missing language.
"""

GOALS_EN = (
    "<p>To establish an exemplary educational institution by integrating revelation-based "
    "(divine) education with secular (worldly) education, supported by a unique and "
    "comprehensive curriculum.</p>"
    "<p>To play a leading role—for the benefit of the nation, the people, and global "
    "society—in implementing an ethical, life-oriented, and work-focused educational system, "
    "while effectively rooting out both secular education devoid of moral values and religious "
    "education devoid of practical application.</p>"
    "<p>To play a pioneering role in building a nation grounded in human values by transforming "
    "the fragile global education system—improving core educational frameworks at both national "
    "and international levels, and integrating co-curricular activities alongside other "
    "vocationally-oriented educational approaches.</p>"
)

GOALS_AR = (
    "تأسيس مؤسسة تعليمية نموذجية من خلال دمج التعليم القائم على الوحي (التعليم الإلهي) "
    "بالتعليم الدنيوي، مدعومًا بمنهج دراسي فريد وشامل.\n\n"
    "أداء دور ريادي — لصالح الوطن والشعب والمجتمع العالمي — في تطبيق نظام تعليمي أخلاقي، "
    "يركز على الحياة والعمل، مع العمل بفعالية على اجتثاث كل من التعليم العلماني المجرد من "
    "القيم الأخلاقية، والتعليم الديني الخالي من التطبيق العملي.\n\n"
    "أداء دور ريادي في تحويل النظام التعليمي العالمي الهش — مما يسهم في تعزيز التعليم على "
    "المستويين الوطني والدولي — والمساعدة في بناء أمة ترتكز على القيم الإنسانية، وذلك من "
    "خلال دمج الأنشطة الموازية للمنهج الدراسي وغير ذلك من المقاربات التعليمية الموجهة نحو "
    "الجوانب المهنية."
)

BEACON_AR = (
    "منارة للأمل: أيها الآباء والأمهات الأفاضل، يا من تتحلون بروح المسؤولية! إن كل طفل هو "
    "أثمن ما تملكه الأسرة وأغلاه؛ فهو كنزٌ يزخر بإمكانات هائلة، وشمس بازغة في أفق المستقبل. "
    "كيف تطمحون إلى تنشئة هذا الطفل العزيز عليكم؟ هل تتمنون أن يجمع بين المعرفة الإلهية "
    "(الحكمة المستمدة من الوحي) وأرقى أشكال التعليم المعاصر، ليصبح بذلك نموذجًا يُحتذى به "
    "في القيادة والتوجيه، على الصعيدين الوطني والدولي؟\n\n"
    "ما الذي تطمح إليه؟ هل ترغب في أن يتقن لغته الأم (البنغالية)، ولغة القرآن الكريم (العربية)، "
    "واللغة العالمية (الإنجليزية)، مع التحلي في الوقت ذاته بقيم أخلاقية راسخة؟ في الوقت الراهن، "
    "ونظرًا لوجود نظام تعليمي مجزأ يتألف من ثلاثة مسارات — وهي التعليم العام، والمدارس القومية "
    "(Qawmi)، والمدارس العالية (Alia Madrasa) — يظل هذا الطموح النبيل مجرد أمنية، دون أن يتحول "
    "يومًا إلى واقع ملموس.\n\n"
    "وهكذا، تأسست «المدرسة القرآنية العالمية المثالية»، القائمة على ثلاث لغات وأربع مهارات، "
    "وتُدار وفق منهج دراسي فريد يدمج هذه العناصر معًا. ويمكن لهذه المدرسة أن تكون منارة أمل "
    "لأمثالكم من الساعين في دروب الحياة، وسط بحر من الظلام الدامس."
)

CHAIRMAN_AR = (
    "<p>بسم الله الرحمن الرحيم</p>"
    "<p>أيها الطلاب والطالبات الأعزاء، وأيها الآباء وأولياء الأمور المحترمون، وأيها المحبون "
    "والداعمون لمؤسستنا، نحييكم جميعًا بأطيب التحيات وأخلص السلام.</p>"
    "<p>إن التعليم الصالح هو عماد الأمم، والمفتاح الأساسي لبناء مجتمع مثالي. وليس الهدف من التعليم "
    "مجرد اكتساب المعارف المدرسية، بل نسعى إلى تربية الطالب على الأخلاق الفاضلة، والقيم الإنسانية، "
    "وإكسابه المهارات الحديثة والقدرة على استخدام التقنيات المعاصرة.</p>"
    "<p>ونؤمن إيمانًا راسخًا بأن طلاب اليوم هم صنّاع بناء العالم الذكي والمتقدم والمزدهر في المستقبل. "
    "ومن هذا المنطلق، تعمل مؤسستنا التعليمية بجهود مخلصة على تنمية مواهب الطلاب وقدراتهم، من خلال "
    "نخبة من المعلمين ذوي الخبرة والكفاءة والإخلاص، إلى جانب توفير الإمكانات والوسائل التعليمية الحديثة.</p>"
    "<p>ونحن لا نسعى فقط إلى تحقيق نتائج متميزة في الامتحانات، بل نلتزم بتنمية المواهب الكامنة في نفوس "
    "الطلاب، وإعدادهم ليكونوا مواطنين صالحين، متخلقين بالأخلاق الحميدة، ومساهمين في خدمة وطنهم وأمتهم.</p>"
    "<p>ونقدم خالص الشكر للمعلمين وأولياء الأمور ومجلس الإدارة على جهودهم المشتركة في المحافظة على "
    "النجاح المستمر للمؤسسة، والانضباط المتقدم، وجودة التعليم.</p>"
    "<p>وإني على يقين وأمل أن مستقبل جميع طلابنا سيكون مشرقًا وناجحًا ومثمرًا، وأن يسيروا في حياتهم "
    "على طريق العلم والأخلاق والإنسانية، ليسهموا في تقدم وطنهم ورفعة أمتهم.</p>"
    "<p>وفي الختام، أسأل الله تعالى أن يوفقنا جميعًا لما فيه خير المؤسسة وطلابها، وأن يمنّ علينا بالخير "
    "والازدهار والنجاح المستمر، وأرجو من الجميع دعمهم وتعاونهم ودعاءهم.</p>"
    "<p>جزاكم الله خيرًا.<br>والسلام عليكم ورحمة الله وبركاته.</p>"
)

CHAIRMAN_TITLE_EN = (
    "BDS, DDS\n"
    "Associate Professor & Head of the Department (Retired)\n"
    "Rajshahi Medical College Hospital\n"
    "(Oral & Dental Surgeon)\n"
    "Chairman\n"
    "Ideal Global Qur'anic School, Rajshahi."
)

CHAIRMAN_TITLE_BN = (
    "বি.ডি.এস, ডি.ডি.এস\n"
    "সহযোগী অধ্যাপক ও বিভাগীয় প্রধান (অব.)\n"
    "রাজশাহী মেডিকেল কলেজ হাসপাতাল\n"
    "(ওরাল অ্যান্ড ডেন্টাল সার্জন)\n"
    "চেয়ারম্যান\n"
    "আইডিয়াল গ্লোবাল কুরআনিক স্কুল, রাজশাহী।"
)

CHAIRMAN_TITLE_AR = (
    "ب.د.س. | د.د.س.\n"
    "أستاذ مشارك ورئيس القسم (متقاعد)\n"
    "مستشفى كلية راجشاهي الطبية\n"
    "(جراح الفم والأسنان)\n"
    "رئيس مجلس الإدارة\n"
    "مدرسة المثالية إيديال غلوبال القرآنية، راجشاهي."
)

CHAIRMAN_NAME_AR = "الأستاذ الدكتور محمد ناهد خُرَّم جوذري"

PRINCIPAL_BN = (
    "السلام عليكم ورحمة الله وبركاته.\n"
    "الحمد لله وحده، والصلاة والسلام على من لا نبي بعده. أما بعد،\n\n"
    "পরম করুণাময় ও অসীম দয়ালু আল্লাহ সুবহানাহু ওয়া তাআলার দরবারে লাখো কোটি শুকরিয়া, "
    "যিনি আমাদের ঐতিহ্যবাহী শিক্ষানগরী রাজশাহীতে একটি যুগোপযোগী, আধুনিক ও নৈতিকতাসম্পন্ন "
    "শিক্ষাপ্রতিষ্ঠান গড়ে তোলার তাওফিক দান করেছেন। ‘থ্রি ল্যাঙ্গুয়েজেস ফোর স্কিলস বেইজড "
    "আইডিয়াল গ্লোবাল কোরআনিক স্কুল’-এর পক্ষ থেকে সম্মানিত অভিভাবক, শুভাকাঙ্ক্ষী এবং প্রিয় "
    "শিক্ষার্থীদের জানাই আন্তরিক মোবারকবাদ।\n\n"
    "একবিংশ শতাব্দীর এই গ্লোবাল চ্যালেঞ্জ মোকাবিলায় আমাদের সন্তানদের শুধু প্রথাগত শিক্ষায় "
    "শিক্ষিত করাই যথেষ্ট নয়, বরং তাদের আন্তর্জাতিক মানের দক্ষ নাগরিক এবং খাঁটি মুসলিম হিসেবে "
    "গড়ে তোলা সময়ের দাবি। এই মহান লক্ষ্যকে সামনে রেখেই আমাদের পথচলা। আমাদের প্রতিষ্ঠানের "
    "মূল চালিকাশক্তি হলো তিনটি ভাষা (বাংলা, ইংরেজি ও আরবি) এবং ভাষার চারটি মৌলিক দক্ষতা "
    "(Listening, Speaking, Reading, Writing)-এর ওপর শিক্ষার্থীদের পূর্ণ পারদর্শী করে তোলা।\n\n"
    "আমাদের বিশেষ বৈশিষ্ট্যসমূহ:\n\n"
    "আধুনিক শিক্ষা: আমরা শতভাগ আন্তর্জাতিক মান বজায় রেখে National Curriculum English Version অনুসরণ করি।\n\n"
    "কোরআনিক শিক্ষা ও হিফজ: সাধারণ শিক্ষার পাশাপাশি আমাদের এখানে শিক্ষার্থীদের জন্য রয়েছে "
    "বিশেষ Pre-Hifz ও Hifz (হিফজ) সম্পন্ন করার সুবর্ণ সুযোগ।\n\n"
    "বহুভাষী গ্লোবাল লিডারশিপ: বাংলা ও ইংরেজির পাশাপাশি দ্বীনি ভাষা হিসেবে আরবির ওপর সমান "
    "দক্ষতা অর্জন করে আমাদের শিক্ষার্থীরা বিশ্বমঞ্চে নেতৃত্ব দেওয়ার যোগ্য হয়ে উঠবে।\n\n"
    "নৈতিকতা ও আধুনিকতার সমন্বয়: আধুনিক বিজ্ঞান ও প্রযুক্তির সাথে ইসলামি মূল্যবোধের এক অপূর্ব সমন্বয় নিশ্চিত করা।\n\n"
    "শিক্ষানগরী রাজশাহীর বুকে আমরা এমন একটি নিরাপদ, আনন্দময় ও আধ্যাত্মিক পরিবেশ নিশ্চিত করতে "
    "প্রতিশ্রুতিবদ্ধ, যেখানে প্রতিটি শিশু তার সুপ্ত প্রতিভার বিকাশ ঘটাতে পারবে। আপনার সন্তানকে "
    "একাধারে আধুনিক শিক্ষায় দক্ষ, বহুভাষী এবং একজন আদর্শ হাফেজে কুরআন ও নেককার মানুষ হিসেবে "
    "গড়ে তুলতে আমরা আপনার আন্তরিক সহযোগিতা ও দোয়া কামনা করি।\n\n"
    "মহান আল্লাহ তাআলা আমাদের এই দ্বীনি ও আধুনিক শিক্ষা প্রচেষ্টাকে কবুল ও মঞ্জুর করুন। আমিন।\n\n"
    "ওয়াসসালাম।"
)

PRINCIPAL_EN = (
    "All praise and gratitude are due to Allah Subhanahu Wa Ta'ala, the Most Gracious and the Most Merciful, "
    "Who has blessed us with the opportunity to establish a modern, time-befitting, and morally enriched "
    "educational institution in the historic education city of Rajshahi. On behalf of 'Three Languages Four "
    "Skills Based Ideal Global Quranic School', I extend my warmest greetings to our respected parents, "
    "well-wishers, and beloved students.\n\n"
    "To face the global challenges of the 21st century, it is no longer enough to educate our children solely "
    "with conventional knowledge. Rather, the demand of the time is to raise them as globally competent "
    "citizens and true Muslims. With this noble vision, our journey continues.\n\n"
    "The core strength of our institution lies in nurturing proficiency in three languages (Bengali, English, "
    "and Arabic) focusing deeply on the four foundational language skills: Listening, Speaking, Reading, and Writing.\n\n"
    "Our Core Distinctive Features:\n\n"
    "Modern Academic Excellence: We strictly implement the National Curriculum English Version while maintaining global education standards.\n\n"
    "Quranic Integration & Hifz: Along with regular academic studies, we offer comprehensive Pre-Hifz and advanced Hifz programs for our students.\n\n"
    "Multilingual Global Leadership: By mastering Arabic alongside Bengali and English, our students are prepared to lead on the global stage as confident Muslims.\n\n"
    "Blending Morality with Modernity: Ensuring a seamless integration of modern science and technology with core Islamic values.\n\n"
    "Here in Rajshahi, we are fully committed to ensuring a safe, joyful, and spiritually nourishing environment "
    "where every child can flourish. We seek your heartfelt cooperation and prayers to transform your child into "
    "a modern professional, a multilingual leader, a Hafez-e-Quran, and a righteous human being.\n\n"
    "May Allah Ta'ala accept our sincere academic and spiritual endeavors. Ameen."
)

PRINCIPAL_AR = (
    "الحمد لله وحده، والصلاة والسلام على من لا نبي بعده. أما بعد،\n\n"
    "الحمد لله رب العالمين، الرحمن الرحيم، الذي أنعم علينا فرصة تأسيس مؤسسة تعليمية حديثة ومناسبة "
    "للعصر وغنية بالقيم الأخلاقية في مدينة التعليم التاريخية راجشاهي. بالنيابة عن «المدرسة القرآنية "
    "العالمية المثالية القائمة على ثلاث لغات وأربع مهارات»، أتقدم بأحر التحيات إلى أولياء أمورنا "
    "المحترمين، والداعمين لنا، وطلابنا الأعزاء.\n\n"
    "لمواجهة التحديات العالمية للقرن الحادي والعشرين، لم يعد يكفي تعليم أطفالنا بالمعرفة التقليدية وحدها. "
    "بل إن متطلبات العصر هي تنشئتهم ليصبحوا مواطنين أكفاء عالميًا ومسلمين حقًا. ومع هذه الرؤية النبيلة، "
    "تستمر مسيرتنا.\n\n"
    "تكمن القوة الأساسية لمؤسستنا في رعاية الكفاءة في ثلاث لغات (البنغالية، والإنجليزية، والعربية) مع "
    "التركيز العميق على مهارات اللغة الأساسية الأربع: الاستماع، والتحدث، والقراءة، والكتابة.\n\n"
    "ميزاتنا الأساسية المميزة:\n\n"
    "التميز الأكاديمي الحديث: نطبق بصرامة المنهج الوطني بالنسخة الإنجليزية، مع الحفاظ على المعايير التعليمية العالمية.\n\n"
    "التكامل القرآني والحفظ: إلى جانب الدراسات الأكاديمية المنتظمة، نقدم برامج شاملة لمرحلة ما قبل الحفظ وبرامج حفظ متقدمة لطلابنا.\n\n"
    "القيادة العالمية متعددة اللغات: من خلال إتقان اللغة العربية إلى جانب البنغالية والإنجليزية، يُعد طلابنا للقيادة على المسرح العالمي كمسلمين واثقين بأنفسهم.\n\n"
    "مزج الأخلاق بالحداثة: ضمان التكامل السلس بين العلوم والتكنولوجيا الحديثة والقيم الإسلامية الأساسية.\n\n"
    "هنا في راجشاهي، نحن ملتزمون تمامًا بضمان بيئة آمنة ومبهجة ومغذية روحيًا، حيث يمكن لكل طفل أن يزدهر. "
    "ونلتمس تعاونكم القلبي ودعاءكم لتحويل طفلكم إلى محترف حديث، وقائد متعدد اللغات، وحافظ للقرآن، وإنسان صالح.\n\n"
    "تقبل الله تعالى مساعينا الأكاديمية والروحية المخلصة. آمين."
)

INTRODUCTION_AR = (
    "في القلب من مدينة التعليم راجشاهي، التي تشرفت بغبار قدمي شاه مخدوم روبوشي (رحمه الله) "
    "واغتسلت بمياه نهر بادما، تقوم المدرسة القرآنية العالمية المثالية، القائمة على ثلاث لغات "
    "وأربع مهارات، في كورت بولونبور، عند "
    "مفترق بي تي آي. وهي مؤسسة حديثة، ذات طريقة خاصة في العمل. ويُدرَّس فيها بالبنغالية "
    "والعربية والنسخة الإنجليزية. وقد جُمع التعليم الإسلامي إلى المعرفة القائمة على العلم "
    "الحديث، ليكون للطلاب بيئة تعلم غنية.\n\n"
    "نريد أن ينمو كل طفل في جسده وعقله وذكائه وروحه، وأن تخرج الموهبة الكامنة فيه. ومن هذا "
    "النمو يخرج علماء إسلاميون، وأطباء يخشون الله، ومهندسون، ومحامون، وعلماء، وتربويون، "
    "وأهل حياة عامة. وإلى جانب علم ميدانهم، يكونون أغنياء بالقرآن والسنة، إن شاء الله، "
    "وينشؤون مواطنين مخلصين للوطن والأمة. هذا هو النجاح الثابت في الدنيا والآخرة.\n\n"
    "ونحن نعمل على أن نصير هذه المؤسسة مدرسة وكلية كاملتين، بفرعين منفصلين للبنين والبنات، "
    "مع حفظ الستر الشرعي.\n\n"
    "وغايتنا أن نبني مدرسة نموذجية بالجمع بين التعليم القائم على الوحي والتعليم الدنيوي، "
    "في منهج له طابعه الخاص. نريد تعليمًا أخلاقيًا، موصولًا بالحياة، متجهًا إلى العمل، حتى "
    "لا ينقطع العلم الديني عن الحياة العملية، ولا ينقطع التعليم العملي عن الدين، وحتى ينال "
    "بنغلاديش وأهلها والعالم الأوسع ثمرة ذلك. ونريد أيضًا أمة تقوم على الكرامة الإنسانية: "
    "تعليمًا أساسيًا أقوى في الداخل والخارج، وإلى جانبه تعلم مصاحب للمنهج وتعلم مهني."
)

VISION_BN = (
    "আমরা কোথায় যেতে চাই?\n\n"
    "কল্যাণময় সমাজ বিনির্মাণে, সর্বমানবিক মূল্যবোধে উজ্জীবিত কাঙ্ক্ষিত প্রজন্ম তৈরি করা।"
)
VISION_EN = (
    "Where do we want to go?\n\n"
    "To build a desirable generation, inspired by universal human values, for the creation "
    "of a wholesome and prosperous society."
)
VISION_AR = (
    "أين نرغب حقًا في الذهاب؟\n\n"
    "بناء جيلٍ مرغوبٍ فيه، يستلهم القيم الإنسانية العالمية، من أجل إيجاد مجتمع سليم ومزدهر."
)

MISSION_BN = (
    "জ্ঞান, দক্ষতা, যোগ্যতা ও নৈতিকতায় শ্রেষ্ঠত্ব অর্জন করা; মেধা, চিন্তাধারা ও সৃজনশীলতার "
    "উৎকর্ষ সাধন করা; দেশপ্রেম ও দায়বদ্ধতা দ্বারা অনুপ্রাণিত নেতৃত্ব গড়ে তোলা এবং সকলের "
    "ইহ ও পরকালীন কল্যাণে ব্যক্তিগত ও সামাজিকভাবে অংশগ্রহণ করা।"
)
MISSION_EN = (
    "To attain excellence in knowledge, skills, competence, and ethics; to foster the "
    "advancement of intellect, thought, and creativity; to cultivate leadership inspired by "
    "patriotism and a sense of responsibility; and to contribute—both individually and "
    "collectively—toward the well-being of all, in this life and the hereafter."
)
MISSION_AR = (
    "تحقيق التميز في المعرفة والمهارات والكفاءة والأخلاق؛ وتعزيز الارتقاء بالعقل والفكر "
    "والإبداع؛ وتنمية قيادة تستلهم روح الوطنية والشعور بالمسؤولية؛ والمساهمة — على المستويين "
    "الفردي والجماعي — في تحقيق الخير للجميع، في هذه الحياة وفي الآخرة."
)

DREAMS_BN = (
    "কিভাবে পূরণ হবে সেই লালিত স্বপ্ন:\n\n"
    "মেধাবীদের জন্য স্কলারশিপের ব্যবস্থা: বিভিন্ন স্তরের শিক্ষার্থীরা তাদের শিক্ষাগত অবস্থার উপর "
    "ভিত্তি করে স্থানীয় ও বিদেশী বৃত্তি বা স্কলারশিপ উপভোগ করবে। আশা করা যায় এটি তাদের টিউশন ফির জন্য যথেষ্ট সহায়ক হবে।\n\n"
    "আন্তর্জাতিক সম্মেলনে অংশগ্রহণ:\n\n"
    "আজ উন্নত বিশ্বের শিক্ষাঙ্গনে কোয়ালিটি কন্ট্রোল সার্কেলের কার্যক্রম শুরু হয়েছে। প্রতিবছর "
    "বিশ্বের সেরা স্কুলগুলো স্ট্যান্ডার্ডস কোয়ালিটি সার্কেলের জন্য আন্তর্জাতিক কনভেনশনে মিলিত হয়। "
    "এসব সম্মেলনে অংশগ্রহণ করে আমরাও অভিজ্ঞতা বিনিময় করব, ইনশাআল্লাহ।"
)
DREAMS_EN = (
    "How that cherished dream will be fulfilled:\n\n"
    "Scholarship opportunities for high-achieving students: Students at various levels will have "
    "access to local and international scholarships based on their academic performance; it is "
    "expected that these will provide significant support toward covering their tuition fees.\n\n"
    "Participation in International Conferences:\n\n"
    "Quality Control Circle (QCC) initiatives have now been established within educational "
    "institutions across the developed world. Each year, top-tier schools from around the globe "
    "gather at international conventions dedicated to Quality Control Circles. By participating "
    "in these international conferences, we, too, will have the opportunity to exchange experiences—Insha'Allah."
)
DREAMS_AR = (
    "كيف سيتحقق ذلك الحلم العزيز:\n\n"
    "فرص المنح الدراسية للطلاب المتفوقين: سيتاح للطلاب في مختلف المراحل الدراسية الحصول على منح "
    "دراسية محلية ودولية بناءً على أدائهم الأكاديمي؛ ومن المتوقع أن توفر هذه المنح دعمًا كبيرًا لتغطية الرسوم الدراسية.\n\n"
    "المشاركة في المؤتمرات الدولية:\n\n"
    "لقد أصبحت مبادرات حلقات مراقبة الجودة جزءًا راسخًا في المؤسسات التعليمية في مختلف دول العالم "
    "المتقدم. وفي كل عام، تجتمع نخبة من المدارس المتميزة من شتى أنحاء العالم في مؤتمرات دولية مخصصة "
    "لهذه الحلقات. ومن خلال المشاركة في هذه المؤتمرات الدولية، ستتاح لنا أيضًا فرصة تبادل الخبرات بإذن الله."
)

HISTORY_AR = (
    "تقوم المدرسة في كورت بولونبور، عند مفترق بي تي آي، في راجشاهي. وتمتد السنة الدراسية "
    "من يناير إلى ديسمبر. ويبيّن التقويم الدراسي والمذكرة اليومية الحصص والامتحانات والعطل والأيام الخاصة.\n\n"
    "كيف سيتحقق ذلك الحلم العزيز: سيتاح للطلاب في مختلف المراحل الدراسية الحصول على منح دراسية "
    "محلية ودولية بناءً على أدائهم الأكاديمي؛ ومن المتوقع أن توفر هذه المنح دعمًا كبيرًا لتغطية الرسوم الدراسية.\n\n"
    "المشاركة في المؤتمرات الدولية: لقد أصبحت مبادرات حلقات مراقبة الجودة جزءًا راسخًا في المؤسسات "
    "التعليمية في مختلف دول العالم المتقدم. وفي كل عام، تجتمع نخبة من المدارس المتميزة من شتى أنحاء "
    "العالم في مؤتمرات دولية مخصصة لهذه الحلقات. ومن خلال المشاركة فيها، ستتاح لنا أيضًا فرصة تبادل الخبرات بإذن الله."
)

QURANIC_AR = (
    "يُطلب التمكن المتساوي من البنغالية والإنجليزية والعربية. وتُبلَّغ المهارات الأربع — "
    "الاستماع والتحدث والقراءة والكتابة — إلى النضج.\n\n"
    "يغطي برنامج ما قبل الحفظ والنظرة مرحلة ما قبل اللعب حتى الصف الأول. ويبدأ حفظ القرآن "
    "في الصف الثاني، بعد هذا الأساس. وبين الصف الخامس والسادس يُراد للطلاب أن يتموا حفظ "
    "القرآن الكريم وأن يفهموا معناه بالبنغالية والإنجليزية. ويُدرس المنهج الوطني بالنسخة "
    "الإنجليزية إلى جانب ذلك، حتى تُتعلم لغة دولية من غير التخلي عن التراث الوطني والقيم.\n\n"
    "ويشمل التدريب الثقافي التلاوة والقراءة بالترتيل والحدر، والنشيد الإسلامي، والتمثيل، "
    "والإلقاء. ويسري الستر الشرعي والسنة المعيشة في المدرسة كلها."
)


WHY = (
    (
        1,
        "A complete syllabus",
        "অত্যাধুনিক সিলেবাস",
        "منهج شامل",
        "A state-of-the-art and comprehensive curriculum.",
        "অত্যাধুনিক ও সমৃদ্ধ সিলেবাস।",
        "منهج دراسي شامل ومتطور وفق أحدث المعايير.",
    ),
    (
        2,
        "Three languages",
        "তিন ভাষায় পাঠদান",
        "ثلاث لغات",
        "Instruction is provided in the mother tongue, Bengali, as well as in Arabic—the language of the Quran—and in English, an international language.",
        "মাতৃভাষা বাংলার পাশাপাশি কোরআনের ভাষা আরবি ও আন্তর্জাতিক ভাষা ইংরেজি ভার্সনে পাঠদান।",
        "تعليم باللغة الأم، البنغالية، إلى جانب العربية — لغة القرآن الكريم — والإنجليزية، وهي لغة عالمية.",
    ),
    (
        3,
        "Hifz with translation",
        "অনুবাদসহ হিফজ",
        "الحفظ مع الترجمة",
        "An excellent opportunity to complete the memorization (Hifz) of the Holy Qur'an—including its translation in both Bengali and English—while progressing from the Pre-Play level through Standard Five.",
        "প্রি-প্লে থেকে স্ট্যান্ডার্ড ফাইভ পর্যন্ত অগ্রসর হওয়ার পাশাপাশি বাংলা ও ইংরেজিতে অনুবাদসহ পবিত্র কোরআনুল কারীমের হিফজ সম্পন্ন করার সুবর্ণ সুযোগ।",
        "فرصة ممتازة لإتمام حفظ القرآن الكريم، مع تعلم ترجمة معانيه باللغتين البنغالية والإنجليزية، وذلك من مرحلة ما قبل الروضة حتى الصف الخامس.",
    ),
    (
        4,
        "Speech in three languages",
        "তিন ভাষায় বক্তৃতা",
        "الخطابة بثلاث لغات",
        "Special focus on developing proficiency in conversation and public speaking across three languages: one's mother tongue (Bengali), the language of the Holy Quran (Arabic), and the international language (English).",
        "মাতৃভাষা বাংলার মতোই আরবি ও ইংরেজিতে পারস্পরিক কথোপকথন ও বক্তৃতায় আদর্শ দক্ষতা অর্জনে বিশেষ পরিচর্যা।",
        "تركيز خاص على تطوير الكفاءة في المحادثة والخطابة بثلاث لغات: اللغة الأم (البنغالية)، ولغة القرآن الكريم (العربية)، واللغة العالمية (الإنجليزية).",
    ),
    (
        5,
        "Modernity and morality",
        "আধুনিকতা ও নৈতিকতা",
        "الحداثة والأخلاق",
        "A remarkable synthesis of modernity and morality.",
        "আধুনিকতা ও নৈতিকতার অপূর্ব সমন্বয়।",
        "مزيج متميز يجمع بين الحداثة والأخلاق.",
    ),
    (
        6,
        "The four skills",
        "চারটি দক্ষতা",
        "المهارات الأربع",
        "The Four Skills: Achieving full competency in listening, speaking, reading, and writing across all three languages—Bengali, English, and Arabic.",
        "ফোর স্কিলস: বাংলা, ইংরেজি ও আরবি—তিনটি ভাষাতেই শোনা, বলা, পড়া ও লেখার উপর পূর্ণ দক্ষতা অর্জন।",
        "المهارات الأربع: تحقيق الكفاءة التامة في الاستماع والتحدث والقراءة والكتابة في اللغات الثلاث جميعها: البنغالية والإنجليزية والعربية.",
    ),
    (
        7,
        "Shar'i purdah",
        "শরঈ পর্দা",
        "الستر الشرعي",
        "Utmost importance is placed on Shar'i (Islamic) purdah (modesty/veiling).",
        "শরঈ পর্দার বিষয়ে সর্বোচ্চ গুরুত্ব প্রদান।",
        "يُولى اهتمام بالغ للستر والاحتشام وفقًا للضوابط الشرعية.",
    ),
    (
        8,
        "Scholars' guidance",
        "আলেমদের তত্ত্বাবধান",
        "إشراف العلماء",
        "Conducted under the direct supervision and guidance of prominent educators and Islamic scholars from both within the country and abroad.",
        "দেশ ও বিদেশের বিশিষ্ট শিক্ষাবিদ ও ইসলামিক স্কলারদের প্রত্যক্ষ তত্ত্বাবধানে ও পরামর্শে পরিচালিত।",
        "تُدار العملية التعليمية تحت الإشراف والتوجيه المباشر لنخبة من التربويين والعلماء المسلمين، من داخل البلاد وخارجها.",
    ),
    (
        9,
        "The Sunnah in practice",
        "সুন্নাতের অনুশীলন",
        "تطبيق السنة",
        "Practical implementation of the Sunnah of the Prophet (PBUH) for everyone, including teachers, students, and staff.",
        "শিক্ষক, শিক্ষার্থী, কর্মকর্তা ও কর্মচারীসহ সকলের জন্য সুন্নতে নববীর বাস্তব অনুশীলন।",
        "التطبيق العملي لسنة النبي ﷺ من قِبَل الجميع، بمن فيهم المعلمون والطلاب وأعضاء الكادر الإداري.",
    ),
    (
        10,
        "Regular examinations",
        "নিয়মিত পরীক্ষা",
        "اختبارات دورية",
        "Weekly and monthly examinations to monitor and improve the quality of education.",
        "শিক্ষার মান উন্নয়ন ও মূল্যায়নে সাপ্তাহিক ও মাসিক পরীক্ষার ব্যবস্থা।",
        "إجراء اختبارات أسبوعية وشهرية لمتابعة جودة التعليم والعمل على تحسينها.",
    ),
    (
        11,
        "3L computer composition",
        "থ্রি-এল কম্পোজ",
        "تكوين 3L",
        "Training in computer-based '3L' composition (typing/word processing).",
        "কম্পিউটারে থ্রি-এল কম্পোজ প্রশিক্ষণ।",
        "التدريب على مهارات الكتابة الحاسوبية بنظام 3L، باستخدام لوحة المفاتيح ومعالجة النصوص.",
    ),
    (
        12,
        "Mathematics",
        "গণিত",
        "الرياضيات",
        "Special emphasis on mathematics, including mental math.",
        "মেন্টাল ম্যাথসহ গণিতের উপর বিশেষ গুরুত্ব।",
        "إيلاء عناية خاصة لمادة الرياضيات، بما في ذلك الحساب الذهني.",
    ),
    (
        13,
        "Quran classes for mothers",
        "মায়েদের কোরআন শিক্ষা",
        "قرآن للأمهات",
        "Special arrangements for female guardians, in an environment consistent with Islamic principles, for the accurate recitation of the Holy Quran, practice sessions, and discussions on essential religious rulings (masa'il).",
        "সম্মানিত মহিলা অভিভাবকদের জন্য দ্বীনি পরিবেশে কোরআনুল কারীমের বিশুদ্ধ তেলাওয়াত, মাশক ও জরুরি মাসআলা-মাসায়েল আলোচনার বিশেষ ব্যবস্থা।",
        "ترتيبات خاصة للنساء، في بيئة تتوافق مع المبادئ الإسلامية، من أجل التلاوة الصحيحة للقرآن الكريم، والتدريب، ومناقشة الأحكام الشرعية الضرورية (المسائل).",
    ),
)


def _from(text, marker, replacement):
    if not text or marker not in text:
        return text
    return text[: text.index(marker)] + replacement


def _once(text, marker, old, new):
    if not text or marker in text or old not in text:
        return text
    return text.replace(old, new, 1)


def apply(apps, schema_editor=None):
    HomeContent = apps.get_model("content", "HomeContent")
    AboutPage = apps.get_model("content", "AboutPage")
    Leader = apps.get_model("content", "Leader")
    home = HomeContent.objects.order_by("id").first()
    if home:
        home.goals_en = GOALS_EN
        home.goals_ar = GOALS_AR
        home.beacon_ar = BEACON_AR
        home.chairman_name_ar = CHAIRMAN_NAME_AR
        home.chairman_title_en = CHAIRMAN_TITLE_EN
        home.chairman_title_bn = CHAIRMAN_TITLE_BN
        home.chairman_title_ar = CHAIRMAN_TITLE_AR
        home.chairman_message_ar = CHAIRMAN_AR
        home.principal_name_ar = "المفتي محمود الحسن"
        home.principal_title_en = "Principal\nIdeal Global Qur'anic School, Rajshahi."
        home.principal_title_bn = "প্রিন্সিপাল\nআইডিয়াল গ্লোবাল কুরআনিক স্কুল, রাজশাহী।"
        home.principal_title_ar = (
            "المدير\nالمدرسة القرآنية العالمية المثالية القائمة على ثلاث لغات وأربع مهارات، راجشاهي."
        )
        home.principal_message_bn = PRINCIPAL_BN
        home.principal_message_en = PRINCIPAL_EN
        home.principal_message_ar = PRINCIPAL_AR
        home.dreams_bn = DREAMS_BN
        home.dreams_en = DREAMS_EN
        if hasattr(home, "dreams_ar"):
            home.dreams_ar = DREAMS_AR
        home.save()
    about = AboutPage.objects.order_by("id").first()
    if about:
        about.introduction_bn = _once(
            about.introduction_bn,
            "থ্রি ল্যাঙ্গুয়েজেস ফোর স্কিলস বেইজড",
            "আইডিয়াল গ্লোবাল কুরআনিক স্কুল",
            "থ্রি ল্যাঙ্গুয়েজেস ফোর স্কিলস বেইজড আইডিয়াল গ্লোবাল কুরআনিক স্কুল",
        )
        about.introduction_en = _once(
            about.introduction_en,
            "Three Languages Four Skills Based",
            "Ideal Global Qur'anic School",
            "Three Languages Four Skills Based Ideal Global Qur'anic School",
        )
        about.introduction_ar = INTRODUCTION_AR
        about.vision_bn = VISION_BN
        about.vision_en = VISION_EN
        about.vision_ar = VISION_AR
        about.mission_bn = MISSION_BN
        about.mission_en = MISSION_EN
        about.mission_ar = MISSION_AR
        about.history_bn = _from(
            about.history_bn,
            "প্রসপেক্টাসে আরও দুটি আশা",
            DREAMS_BN,
        )
        about.history_en = _from(
            about.history_en,
            "The prospectus states two further hopes.",
            DREAMS_EN,
        )
        about.history_ar = HISTORY_AR
        about.quranic_approach_ar = QURANIC_AR
        about.principal_message_bn = PRINCIPAL_BN
        about.principal_message_en = PRINCIPAL_EN
        about.principal_message_ar = PRINCIPAL_AR
        about.save()
    chair = Leader.objects.filter(panel="chairman").order_by("id").first()
    if chair:
        chair.role_en = CHAIRMAN_TITLE_EN
        chair.role_bn = CHAIRMAN_TITLE_BN
        chair.save()
    principal = Leader.objects.filter(panel="principal").order_by("id").first()
    if principal:
        principal.role_en = "Principal\nIdeal Global Quranic School, Rajshahi."
        principal.role_bn = "প্রিন্সিপাল\nআইডিয়াল গ্লোবাল কুরআনিক স্কুল, রাজশাহী।"
        principal.save()
    WhyChooseItem = apps.get_model("content", "WhyChooseItem")
    for order, title_en, title_bn, title_ar, description_en, description_bn, description_ar in WHY:
        item = WhyChooseItem.objects.filter(order=order).order_by("id").first()
        if not item or not hasattr(item, "title_ar"):
            continue
        item.title_en = title_en
        item.title_bn = title_bn
        item.title_ar = title_ar
        item.description_en = description_en
        item.description_bn = description_bn
        item.description_ar = description_ar
        item.save()


CALENDAR_BN_OLD = "শিক্ষাবর্ষ জানুয়ারি থেকে ডিসেম্বর। একাডেমিক ক্যালেন্ডার ও ডায়েরিতে ক্লাস, পরীক্ষা, ছুটি ও বিশেষ দিবস সাজানো থাকে।"
CALENDAR_BN = "জানুয়ারি হতে ডিসেম্বর মাস হবে শিক্ষাবর্ষ। পুরা বছরটিকে নিয়মিত ক্লাস, পরীক্ষা, ছুটি ও বিভিন্ন দিবসে বিভক্ত করে একাডেমিক ক্যালেন্ডার ও ডায়েরি প্রণয়ন করা হয়।"
CALENDAR_EN_OLD = "The academic year runs from January to December. An academic calendar and a diary set out classes, examinations, holidays, and special days."
CALENDAR_EN = "The academic year spans from January to December. An academic calendar and a diary are prepared, with the entire year structured to include regular classes, examinations, holidays, and the observance of various special days."
CALENDAR_AR_OLD = "وتمتد السنة الدراسية من يناير إلى ديسمبر. ويبيّن التقويم الدراسي والمذكرة اليومية الحصص والامتحانات والعطل والأيام الخاصة."
CALENDAR_AR = "تمتد السنة الدراسية من شهر يناير إلى شهر ديسمبر. ويتم إعداد تقويم دراسي وجدول زمني، حيث يُنظَّم العام بأكمله ليشمل الحصص الدراسية المنتظمة، والامتحانات، والعطل، وإحياء المناسبات الخاصة المختلفة."

GAIN_BN = (
    "থ্রি ল্যাঙ্গুয়েজেস কারিকুলাম\n\n"
    "মাতৃভাষা বাংলা, আন্তর্জাতিক ভাষা ইংরেজি এর পাশাপাশি কোরআনের ভাষা আরবির উপর সমান পারদর্শিতা অর্জন।\n\n"
    "ফোর স্কিলস\n\n"
    "শোনা, বলা, পড়া ও লেখা। এই চারটি বিষয়ের দক্ষতায় পূর্ণতা অর্জন।\n\n"
    "কেয়ারিং সেবা\n\n"
    "শারীরিক ও মানসিক বিকাশে শিশু মনোবিজ্ঞানী, খাদ্য ও পুষ্টি বিশেষজ্ঞ এবং চিকিৎসক কর্তৃক সেবা প্রদান।\n\n"
    "হিফযুল কোরআন\n\n"
    "কেজি ও স্ট্যান্ডার্ড ওয়ান থেকে প্রি-হিফজ তথা নাযরা সম্পূর্ণ করে দ্বিতীয় শ্রেণি বা স্ট্যান্ডার্ড টু থেকে হিফযুল কোরআন কার্যক্রম শুরু। "
    "পঞ্চম শ্রেণি বা স্ট্যান্ডার্ড ফাইভ থেকে ষষ্ঠ শ্রেণি বা স্ট্যান্ডার্ড সিক্স পর্যন্ত সময়কালে বাংলা ও ইংরেজি উভয় ভার্সনে, বাংলা ও ইংরেজিতে অর্থসহ পবিত্র কুরআনুল কারীমের হিফয সম্পন্ন করুন।\n\n"
    "কারিকুলাম ও ভার্সন\n\n"
    "ন্যাশনাল কারিকুলাম ইংলিশ ভার্সন অধ্যয়নের মাধ্যমে আন্তর্জাতিক ভাষা জানার পাশাপাশি জাতীয় ঐতিহ্য ও মূল্যবোধ সংরক্ষণ।\n\n"
    "সাংস্কৃতিক চর্চা\n\n"
    "সাংস্কৃতিক প্রতিভা বিকাশে তারতিল ও হদরসহ কেরাতুল কোরআন, ইসলামিক সংগীত, অভিনয় ও আবৃত্তিসহ বিভিন্ন ইভেন্টে প্রশিক্ষণ গ্রহণের মাধ্যমে নিজেকে বিকশিত করার সুযোগ।\n\n"
    "শারীরিক ও সাংস্কৃতিক কার্যক্রম\n\n"
    "নিয়মিত প্যারেড, ইনডোর গেমস এবং বার্ষিক ক্রীড়া ও সাংস্কৃতিক প্রতিযোগিতার মতো কার্যকলাপ। এগুলো শারীরিক প্রশিক্ষণ ও সুস্বাস্থ্য গড়ে তুলতে সহায়তা করে।\n\n"
    "খেলাধুলা\n\n"
    "উপযুক্ত পরিবেশে ফুটবল, ক্রিকেট, ব্যাডমিন্টন ও সাঁতারসহ বিভিন্ন খেলাধুলার বিশেষ প্রশিক্ষণ প্রদান করা।\n\n"
    "সাংস্কৃতিক দক্ষতা\n\n"
    "একাধিক টিভি চ্যানেলের মাধ্যমে সাংস্কৃতিক ক্ষেত্রে নিজ দক্ষতা প্রদর্শন।"
)
GAIN_EN = (
    "Three Languages Curriculum\n\n"
    "Achieving equal proficiency in one's mother tongue (Bengali), the international language (English), and the language of the Quran (Arabic).\n\n"
    "Four Skills\n\n"
    "To bring proficiency in the four skills — listening, speaking, reading, and writing to full maturity.\n\n"
    "Caring service\n\n"
    "Services provided by child psychologists, food and nutrition experts, and physicians to support physical and mental development.\n\n"
    "Hifzul Quran\n\n"
    "The Hifzul Quran (Quran memorization) program begins in Grade 2 (Standard 2), following the completion of foundational studies — ranging from Pre-Play/Kindergarten through Grade 1 (Standard 1) — which include Pre-Hifz (preparatory Quranic studies) and Nazra (recitation of the Quran). "
    "By the end of the period spanning Grade 5 (Standard 5) to Grade 6 (Standard 6), students complete the memorization of the Holy Quran, including an understanding of its meaning.\n\n"
    "Curriculum and version\n\n"
    "By studying the English version of the National Curriculum, students can learn international languages and preserve national traditions and values.\n\n"
    "Cultural practice\n\n"
    "An opportunity for self-development through training in various fields — such as the recitation of the Holy Quran (including tartil and hadr), Islamic music, acting, and elocution — to foster one's cultural talents.\n\n"
    "Physical and cultural activities\n\n"
    "Activities such as regular parades, indoor games, and annual sports and cultural competitions — furthermore, these contribute to physical training and the development of good health.\n\n"
    "Sports\n\n"
    "To provide specialized training in various sports — including football, cricket, badminton, and swimming — within a suitable environment.\n\n"
    "Cultural skill\n\n"
    "Demonstrating one's skills in the cultural sphere through various TV channels."
)
GAIN_AR = (
    "منهج اللغات الثلاث\n\n"
    "تحقيق كفاءة متساوية في اللغة الأم (البنغالية)، واللغة الدولية (الإنجليزية)، ولغة القرآن (العربية).\n\n"
    "المهارات الأربع\n\n"
    "الاستماع، والتحدث، والقراءة، والكتابة. الارتقاء بالكفاءة في هذه المجالات الأربعة إلى مرحلة النضج الكامل.\n\n"
    "خدمة الرعاية\n\n"
    "خدمات يقدمها أخصائيو علم نفس الأطفال، وخبراء الغذاء والتغذية، والأطباء لدعم النمو البدني والعقلي.\n\n"
    "حفظ القرآن\n\n"
    "يبدأ برنامج حفظ القرآن في الصف الثاني، بعد إتمام المراحل التأسيسية من مرحلة ما قبل الروضة وحتى الصف الأول، والتي تشمل دراسات تمهيدية للحفظ وقراءة القرآن (النظرة). "
    "وبحلول نهاية الفترة الممتدة من الصف الخامس إلى الصف السادس، يتم الطلاب حفظ القرآن الكريم مع استيعاب معانيه، في النسختين البنغالية والإنجليزية.\n\n"
    "المنهج والنسخة\n\n"
    "من خلال دراسة النسخة الإنجليزية من المنهج الوطني، يمكن للطلاب تعلم لغة دولية والحفاظ على التقاليد والقيم الوطنية.\n\n"
    "الممارسة الثقافية\n\n"
    "فرصة لتطوير الذات من خلال التدريب في مجالات متنوعة، مثل تلاوة القرآن الكريم بالترتيل والحدر، والموسيقى الإسلامية، والتمثيل، والإلقاء، وذلك بهدف تنمية المواهب الثقافية.\n\n"
    "الأنشطة البدنية والثقافية\n\n"
    "أنشطة مثل العروض المنتظمة، والألعاب الداخلية، والمسابقات الرياضية والثقافية السنوية. وهي تسهم في التدريب البدني وتعزيز الصحة الجيدة.\n\n"
    "الرياضة\n\n"
    "توفير تدريب متخصص في رياضات متنوعة، بما في ذلك كرة القدم والكريكيت والريشة الطائرة والسباحة، ضمن بيئة ملائمة.\n\n"
    "المهارة الثقافية\n\n"
    "إبراز مهارات المرء في المجال الثقافي عبر قنوات تلفزيونية متنوعة."
)

BENEFITS_BN = (
    "অত্যাধুনিক পাঠাগারের সুবিধা।\n\n"
    "নিয়মিত হেলথ চেক-আপ।\n\n"
    "সাপ্তাহিক ও মাসিক পরীক্ষা — পাঠ মূল্যায়ন।\n\n"
    "শিক্ষক অভিভাবক মতবিনিময় সভা।\n\n"
    "জাতীয় ও আন্তর্জাতিক শিক্ষাবিদদের সমন্বয়ে একাডেমিক কাউন্সিল।\n\n"
    "আন্তর্জাতিক শিক্ষানীতি অনুসরণে প্রতি শ্রেণি/শাখাতে শিক্ষার্থীর সংখ্যা অনূর্ধ্ব ৩০।\n\n"
    "স্কুল ম্যানেজমেন্ট সফটওয়্যার — শিক্ষার্থীদের সুবিধা: স্টুডেন্ট প্রোফাইল, অ্যাটেনডেন্স, ক্লাস রুটিন, সিলেবাস, নোটিশ ও ইভেন্ট, ফিস, অনলাইন পেমেন্ট, এক্সাম শিডিউল, রেজাল্ট, ক্লাস নোট।"
)
BENEFITS_EN = (
    "Facilities of a state-of-the-art library.\n\n"
    "Regular health check-up.\n\n"
    "System for assessing learning through weekly and monthly tests.\n\n"
    "Teacher-Parent Consultation Meeting.\n\n"
    "Academic Council comprising national and international education experts.\n\n"
    "In line with international educational policy, the number of students in each class/section shall not exceed 30.\n\n"
    "School management software — features for students: student profile, attendance, class routine, syllabus, notices and events, fees, online payment, exam schedule, results, class notes."
)
BENEFITS_AR = (
    "مرافق لمكتبة متطورة للغاية.\n\n"
    "فحص صحي دوري.\n\n"
    "نظام لتقييم التعلم من خلال اختبارات أسبوعية وشهرية.\n\n"
    "اجتماع تشاوري بين المعلم وأولياء الأمور.\n\n"
    "مجلس أكاديمي يضم خبراء تربويين من داخل البلاد وخارجها.\n\n"
    "تماشيًا مع السياسة التعليمية الدولية، يجب ألا يتجاوز عدد الطلاب في كل صف/شعبة ٣٠ طالبًا.\n\n"
    "برنامج إدارة المدارس — مزايا الطلاب: ملف الطالب، الحضور، الجدول الدراسي، المنهج، الإعلانات والفعاليات، الرسوم، الدفع الإلكتروني، جدول الامتحانات، النتائج، الملاحظات الدراسية."
)

TUITION_BN = (
    "শিক্ষার্থীদের মাসিক বেতন প্রতি চলতি মাসের এক থেকে সাত তারিখের মধ্যে পরিশোধযোগ্য।\n\n"
    "উক্ত সময়ের মধ্যে পরিশোধ করতে না পারলে কর্তৃপক্ষকে যথাযথ নিয়মে অবহিত করে যৌক্তিক সময়ের মধ্যে পরিশোধ করবেন, ইনশাআল্লাহ।"
)
TUITION_EN = (
    "Students' monthly tuition fees are payable between the 1st and the 7th of the current month.\n\n"
    "If payment cannot be made within the specified timeframe, you must notify the authorities in accordance with the prescribed procedure and make the payment within a reasonable period."
)
TUITION_AR = (
    "تُستحق الرسوم الدراسية الشهرية للطلاب في الفترة ما بين اليوم الأول واليوم السابع من الشهر الجاري.\n\n"
    "إذا تعذّر إجراء الدفع خلال الإطار الزمني المحدد، فيجب عليك إخطار السلطات وفقًا للإجراءات المقررة، وإتمام عملية الدفع خلال فترة زمنية معقولة."
)


def apply_forma3(apps, schema_editor=None):
    HomeContent = apps.get_model("content", "HomeContent")
    AboutPage = apps.get_model("content", "AboutPage")
    home = HomeContent.objects.order_by("id").first()
    if home and hasattr(home, "child_gain_ar"):
        home.child_gain_bn = GAIN_BN
        home.child_gain_en = GAIN_EN
        home.child_gain_ar = GAIN_AR
        home.holistic_bn = BENEFITS_BN
        home.holistic_en = BENEFITS_EN
        home.holistic_ar = BENEFITS_AR
        home.tuition_bn = TUITION_BN
        home.tuition_en = TUITION_EN
        home.tuition_ar = TUITION_AR
        home.save()
    about = AboutPage.objects.order_by("id").first()
    if about:
        about.history_bn = _once(about.history_bn, CALENDAR_BN, CALENDAR_BN_OLD, CALENDAR_BN)
        about.history_en = _once(about.history_en, CALENDAR_EN, CALENDAR_EN_OLD, CALENDAR_EN)
        about.history_ar = _once(about.history_ar, CALENDAR_AR, CALENDAR_AR_OLD, CALENDAR_AR)
        about.save()


PORTAL_BN = (
    "কম্পিউটার বা ল্যাপটপের জন্য প্রথমে ইন্টারনেট সংযোগ চালু করতে হবে।\n\n"
    "www.igqsbd.com সাইট খুলে Login অপশনে গিয়ে ইউজার আইডি ও পাসওয়ার্ড দিতে হবে।\n\n"
    "মোবাইলের জন্য: গুগল প্লে-স্টোর থেকে Exam Edu ডাউনলোড করে খুলতে হবে। সেখানে ইউজার আইডি ও পাসওয়ার্ড দিতে হবে।\n\n"
    "উল্লেখ্য যে, স্কুল থেকে ইউজার আইডি ও পাসওয়ার্ড সংগ্রহ করতে হবে। একবার ব্যবহার করার পর ইচ্ছে করলে পাসওয়ার্ড পরিবর্তন করতে পারবেন।"
)
PORTAL_EN = (
    "For computers and laptops: first, ensure you have an active internet connection. "
    "Visit the website www.igqsbd.com, go to the Login option, and enter your user ID and password.\n\n"
    "For mobile devices: download the Exam Edu app from the Google Play Store, open it, and enter your user ID and password.\n\n"
    "Please note that you must obtain your user ID and password from the school. Once you have used them, you may change the password if you wish."
)
PORTAL_AR = (
    "لأجهزة الكمبيوتر والحاسوب المحمول: تأكد أولًا من وجود اتصال نشط بالإنترنت. "
    "تفضل بزيارة الموقع www.igqsbd.com، وانتقل إلى خيار تسجيل الدخول، ثم أدخل اسم المستخدم وكلمة المرور.\n\n"
    "للأجهزة المحمولة: نزّل تطبيق Exam Edu من متجر Google Play، ثم افتحه وأدخل اسم المستخدم وكلمة المرور.\n\n"
    "يُرجى العلم بأنه يجب الحصول على اسم المستخدم وكلمة المرور من المدرسة. وبعد استخدامهما يمكن تغيير كلمة المرور إن رغبت في ذلك."
)

FEE_PAY_BN = (
    "বাসায় বসে খুব সহজেই বিদ্যালয়ের সকল ফি প্রদান করুন।\n\n"
    "শিক্ষার্থী প্রোফাইল থেকে Pay Now অপশনে ক্লিক করুন।\n\n"
    "পেমেন্ট মেথড সিলেক্ট করুন: কার্ড, মোবাইল ব্যাংকিং, বা নেট ব্যাংকিং।\n\n"
    "প্রয়োজনীয় নির্দেশনা অনুসরণ করে পেমেন্ট সম্পন্ন করুন।"
)
FEE_PAY_EN = (
    "Pay all your school fees easily from home.\n\n"
    "Click on the Pay Now option in the student profile.\n\n"
    "Select your preferred payment method: card, mobile banking, or net banking.\n\n"
    "Follow the provided instructions to complete the payment."
)
FEE_PAY_AR = (
    "سدّد جميع رسوم المدرسة بسهولة من المنزل.\n\n"
    "اضغط على خيار Pay Now في ملف الطالب.\n\n"
    "اختر وسيلة الدفع التي تفضلها: البطاقة، أو الخدمات المصرفية عبر الهاتف المحمول، أو الخدمات المصرفية عبر الإنترنت.\n\n"
    "اتبع التعليمات الموضحة لإتمام عملية الدفع."
)

UNIFORM_BN = (
    "শিক্ষার্থীদের ইউনিফর্ম (বালক)\n\n"
    "টুপি: জালি সাদা সুতার।\n"
    "শার্ট: নেভি ব্লু রঙের প্লেইন।\n"
    "প্যান্ট: অ্যাশ কালারের প্লেইন।\n"
    "জুতা: সাদা কেডস।\n"
    "মোজা: সাদা।\n"
    "শীতকাল: অ্যাশ কালার সোয়েটার বা প্রিন্স কোট।\n\n"
    "শিক্ষার্থীদের ইউনিফর্ম (বালিকা)\n\n"
    "প্রি-প্লে থেকে তৃতীয় শ্রেণি বা স্ট্যান্ডার্ড থ্রি।\n"
    "হিজাব: নেভি ব্লু (লাইট) ও অ্যাশ কালার মিশ্রিত, প্রতিষ্ঠানের নির্ধারিত ডিজাইনের।\n"
    "বোরকা: নেভি ব্লু (লাইট), অ্যাশ কালারের বর্ডারযুক্ত।\n"
    "সালোয়ার: অ্যাশ কালার।\n"
    "জুতা: সাদা কেডস।\n"
    "মোজা: সাদা।\n"
    "শীতকালে: অ্যাশ কালার সোয়েটার বা প্রিন্স কোট।"
)
UNIFORM_EN = (
    "Student uniform (boys)\n\n"
    "Cap: white mesh-patterned cotton cap.\n"
    "Shirt: plain navy blue.\n"
    "Trousers: plain ash-coloured.\n"
    "Shoes: white sneakers.\n"
    "Socks: white.\n"
    "Winter: ash-coloured sweater or Prince coat.\n\n"
    "Student uniform (girls)\n\n"
    "Pre-play through Class 3 / Standard 3.\n"
    "Hijab: light navy blue and ash-coloured, in the design prescribed by the institution.\n"
    "Burqa: light navy blue with an ash-coloured border.\n"
    "Salwar: ash-coloured.\n"
    "Shoes: white sneakers.\n"
    "Socks: white.\n"
    "Winter: ash-coloured sweater or Prince coat."
)
UNIFORM_AR = (
    "زي الطلاب (بنين)\n\n"
    "القبعة: قبعة بيضاء قطنية ذات تصميم شبكي.\n"
    "القميص: سادة بلون كحلي.\n"
    "البنطال: سادة بلون رمادي فاتح.\n"
    "الحذاء: حذاء رياضي أبيض.\n"
    "الجوارب: بيضاء.\n"
    "فصل الشتاء: سترة أو معطف أمير بلون رمادي فاتح.\n\n"
    "زي الطالبات\n\n"
    "من مرحلة ما قبل الروضة حتى الصف الثالث.\n"
    "الحجاب: بلون كحلي فاتح ورمادي فاتح، وفق التصميم المعتمد من المؤسسة.\n"
    "البرقع: كحلي فاتح بحافة رمادية فاتحة.\n"
    "السروال: بلون رمادي فاتح.\n"
    "الحذاء: حذاء رياضي أبيض.\n"
    "الجوارب: بيضاء.\n"
    "فصل الشتاء: سترة أو معطف أمير بلون رمادي فاتح."
)

PREPLAY_BN = (
    "বাংলা ভার্সন:\n\n"
    "সরকারি প্রাক-প্রাথমিক ও নূরানী সিলেবাস পাঠ্যক্রম অনুযায়ী।\n\n"
    "বর্ণ পরিচিতি: আরবি হরফ ২৯টি, বাংলা ৫০টি, ইংরেজি ২৬টি।\n\n"
    "নুকতা, হরফ ও তানবিনের পরিচয়।\n\n"
    "আরবি হরফ, বাংলা বর্ণমালা এবং ইংরেজি লেটার, আর গণিতের ১ থেকে ১০ পর্যন্ত সংখ্যা দিয়ে ছন্দে ছন্দে ৭০০-এর অধিক শব্দ মুখস্থ। থ্রি ল্যাঙ্গুয়েজেস: বাংলা ২, আরবি ২, ইংরেজি ২।\n\n"
    "৩এল হাদিস মুখস্থ তিনটি।\n\n"
    "সূরা ফাতেহা মুখস্থ।\n\n"
    "মাসনুন দোয়া ও মাসাআলা-মাসায়েল।"
)
PREPLAY_EN = (
    "Bengali version:\n\n"
    "In accordance with the government pre-primary and Noorani syllabus and curriculum.\n\n"
    "Introduction to scripts: 29 Arabic letters, 50 Bengali letters, and 26 English letters.\n\n"
    "Introduction to nuqta (diacritical dots), individual letters, and tanwin (vowel markers).\n\n"
    "Memorization of more than 700 words — in Arabic, Bengali, and English — presented through rhythmic patterns, incorporating the Arabic, Bengali, and English alphabets, as well as numbers from 1 to 10. Three languages: Bangla 2, Arabic 2, English 2.\n\n"
    "Memorization of 3 Hadith, in three languages.\n\n"
    "Memorization of Surah Al-Fatiha.\n\n"
    "Masnun duas and essential masa'il."
)
PREPLAY_AR = (
    "النسخة البنغالية:\n\n"
    "وفق المنهج الحكومي لمرحلة ما قبل الابتدائي ومنهج نوراني.\n\n"
    "التعريف بالحروف: ٢٩ حرفًا عربيًا، و٥٠ حرفًا بنغاليًا، و٢٦ حرفًا إنجليزيًا.\n\n"
    "التعريف بالنقطة والحروف المفردة والتنوين.\n\n"
    "حفظ أكثر من ٧٠٠ كلمة بالعربية والبنغالية والإنجليزية، تُقدَّم في أنماط إيقاعية، مع حروف الأبجدية العربية والبنغالية والإنجليزية والأرقام من ١ إلى ١٠. ثلاث لغات: البنغالية ٢، والعربية ٢، والإنجليزية ٢.\n\n"
    "حفظ ثلاثة أحاديث بثلاث لغات.\n\n"
    "حفظ سورة الفاتحة.\n\n"
    "الأدعية المأثورة والمسائل الدينية الأساسية."
)

PLAY_BN = (
    "ইংরেজি ভার্সন: এমডিআইএস সিলেবাস ও কারিকুলাম অনুসারে।\n"
    "বাংলা ভার্সন: সরকারি প্রাক-প্রাথমিক, নূরানী সিলেবাস ও পাঠ্যক্রম অনুযায়ী।\n\n"
    "বর্ণ পরিচিতি: আরবি হরফ ২৯টি। বাংলা বর্ণমালা: স্বরবর্ণ ১১টি, ব্যঞ্জনবর্ণ ৩৯টি। ইংরেজি আলফাবেট: ভাওয়েল ৫টি, কনসোনেন্ট ২১টি।\n\n"
    "নুকতা, হরকত ও তানবিনের পরিচয়।\n\n"
    "ভাগের ও তাজবিদের হরফ পরিচিতি।\n\n"
    "আরবি, বাংলা ও ইংরেজি বর্ণমালাসহ ১ থেকে ১০ পর্যন্ত সংখ্যা দিয়ে ছন্দে ছন্দে ৭০০-এর অধিক শব্দ মুখস্থ। থ্রি ল্যাঙ্গুয়েজেস: বাংলা ২, আরবি ২, ইংরেজি ২।\n\n"
    "অনুর্ধ্ব ২ বর্ণ দিয়ে শব্দ গঠন ও বানান লিখন।\n\n"
    "নূরানী পদ্ধতিতে বর্ণ লিখন ও হস্তলিপির প্রশিক্ষণ।\n\n"
    "কালেমা তাইয়্যেবা ও কালেমা শাহাদাত থ্রি ল্যাঙ্গুয়েজেস।\n\n"
    "মাসায়েল: ওজু করার তারিকা, ওজুর ফরজসমূহ।\n\n"
    "থ্রি ল্যাঙ্গুয়েজেস হাদিস মুখস্থ তিন থেকে ছয় (প্রতি সেমিস্টারে দুইটি)।\n\n"
    "সূরা মুখস্থ: সূরা ফাতিহাসহ ধারণ ক্ষমতা অনুযায়ী থ্রি ল্যাঙ্গুয়েজেস।"
)
PLAY_EN = (
    "English version: based on the MDIS syllabus and curriculum.\n"
    "Bengali version: in accordance with the government pre-primary and Noorani syllabus and curriculum.\n\n"
    "Introduction to characters and letters: 29 Arabic letters. Bengali alphabet: 11 vowels and 39 consonants. English alphabet: 5 vowels and 21 consonants.\n\n"
    "Introduction to nuqta (diacritical dots), harakat (vowel marks), and tanwin (nunation).\n\n"
    "Introduction to Arabic letters and proper pronunciation (Tajweed).\n\n"
    "Memorization of more than 700 words — presented in a rhythmic, engaging format — across three languages (Arabic, Bengali, and English), along with the alphabets and numbers 1 through 10. Bangla 2, Arabic 2, English 2.\n\n"
    "Forming words and practising spelling using two-letter combinations.\n\n"
    "Training in letter formation and handwriting, following the Noorani method.\n\n"
    "Learning the Kalima Tayyibah and the Kalima Shahadat in three languages.\n\n"
    "Masa'il: the method of performing wudu, and the obligatory parts of wudu.\n\n"
    "Memorization of Hadith in three languages, from three to six, two per semester.\n\n"
    "Memorizing surahs, including Surah Al-Fatiha, in three languages, according to each child's capacity."
)
PLAY_AR = (
    "النسخة الإنجليزية: وفق منهج مدرسة منارة دكا الدولية ومقررها.\n"
    "النسخة البنغالية: وفق المنهج الحكومي لمرحلة ما قبل الابتدائي ومنهج نوراني.\n\n"
    "التعريف بالحروف: ٢٩ حرفًا عربيًا. الأبجدية البنغالية: ١١ حرفًا متحركًا و٣٩ حرفًا ساكنًا. الأبجدية الإنجليزية: ٥ حروف متحركة و٢١ حرفًا ساكنًا.\n\n"
    "التعريف بالنقطة والحركات والتنوين.\n\n"
    "مقدمة في الحروف العربية والنطق الصحيح والتجويد.\n\n"
    "حفظ أكثر من ٧٠٠ كلمة بأسلوب إيقاعي مشوّق في ثلاث لغات — العربية والبنغالية والإنجليزية — مع الحروف الأبجدية والأرقام من ١ إلى ١٠. البنغالية ٢، والعربية ٢، والإنجليزية ٢.\n\n"
    "تكوين الكلمات والتدرب على التهجئة بتركيبات لا تزيد على حرفين.\n\n"
    "التدريب على رسم الحروف وكتابتها وفق الطريقة النورانية.\n\n"
    "تعلّم كلمة الطيبة وكلمة الشهادة بثلاث لغات.\n\n"
    "المسائل: كيفية الوضوء، وفرائض الوضوء.\n\n"
    "حفظ الأحاديث بثلاث لغات، من ثلاثة إلى ستة، بمعدل حديثين في كل فصل دراسي.\n\n"
    "حفظ السور، ومنها سورة الفاتحة، بثلاث لغات، بحسب قدرة كل طفل."
)

NURSERY_BN = (
    "মক্তব সমমান।\n\n"
    "ইংরেজি ভার্সন: মানারাত ঢাকা ইন্টারন্যাশনাল স্কুল (এমডিআইএস) কারিকুলাম অনুসৃত।\n"
    "বাংলা ভার্সন: সরকারি প্রাক-প্রাথমিক সিলেবাস ও কারিকুলাম অনুসৃত।\n\n"
    "শব্দের বানান ও শব্দ গঠন।\n\n"
    "নূরানী পদ্ধতিতে সুন্দর হস্তলিপি প্রশিক্ষণ।\n\n"
    "ছন্দে ছন্দে পবিত্র কুরআনের কারীমের শব্দ দিয়ে থ্রি ল্যাঙ্গুয়েজেস অনুশীলন।\n\n"
    "হরফ দিয়ে প্রচলিত বহুল ব্যবহৃত শব্দ ভাণ্ডার, ছন্দবিহীন।\n\n"
    "জীবন ঘনিষ্ঠ দৈনন্দিন বহুল ব্যবহৃত শব্দ ও বাক্যের অনুশীলন।\n\n"
    "প্রি-নাযেরা কার্যক্রম সম্পন্ন, তথা তাজবীদের মৌলিক বিষয়গুলোর ধারণা প্রদান।\n\n"
    "হাদিস মুখস্থ থ্রি ল্যাঙ্গুয়েজেস, ৬ থেকে ১২ পূর্বের রিভিশনসহ।\n\n"
    "সূরা মুখস্থ থ্রি ল্যাঙ্গুয়েজেস: সূরা ফাতিহা, ইখলাস ও কাউসার।\n\n"
    "মৌলিক কালিমাসহ জরুরি মাসায়েল, নূরানী বোর্ডের অনুসরণ।\n\n"
    "ইসলামী সহীহ আকিদা।"
)
NURSERY_EN = (
    "Maktab equivalent.\n\n"
    "English version: follows the curriculum of Manarat Dhaka International School (MDIS).\n"
    "Bengali version: follows the government pre-primary syllabus and curriculum.\n\n"
    "Spelling and word formation.\n\n"
    "Training in neat handwriting using the Noorani method.\n\n"
    "Practice in three languages using vocabulary from the Holy Quran, presented through rhymes.\n\n"
    "Building a vocabulary of commonly used words derived from individual letters, without the use of rhymes.\n\n"
    "Practice of commonly used, everyday words and phrases relevant to daily life.\n\n"
    "Completion of the Pre-Nazra curriculum, including an introduction to the basic principles of Tajweed.\n\n"
    "Memorization of Hadith in three languages, including a review of material covered in previous levels (for ages 6–12).\n\n"
    "Memorization of surahs in three languages: Surah Al-Fatiha, Al-Ikhlas, and Al-Kawthar.\n\n"
    "Instruction on essential Islamic rulings (masa'il) and the fundamental kalimas, following the Noorani Board curriculum.\n\n"
    "Sound Islamic aqeedah."
)
NURSERY_AR = (
    "ما يعادل المكتَب.\n\n"
    "النسخة الإنجليزية: تتبع منهج مدرسة منارة دكا الدولية.\n"
    "النسخة البنغالية: تتبع المنهج الحكومي لمرحلة ما قبل الابتدائي.\n\n"
    "التهجئة وتكوين الكلمات.\n\n"
    "التدريب على خط واضح وفق الطريقة النورانية.\n\n"
    "تدريب بثلاث لغات باستخدام مفردات من القرآن الكريم، تُقدَّم في قوالب إيقاعية.\n\n"
    "رصيد من الكلمات الشائعة المبنية من الحروف، من غير إيقاع.\n\n"
    "التدرب على الكلمات والجمل اليومية المستخدمة في الحياة.\n\n"
    "إتمام برنامج ما قبل النظرة، مع التعريف بأساسيات التجويد.\n\n"
    "حفظ الأحاديث بثلاث لغات، مع مراجعة ما سبق للأعمار من ٦ إلى ١٢.\n\n"
    "حفظ السور بثلاث لغات: سورة الفاتحة والإخلاص والكوثر.\n\n"
    "الكلمات الأساسية والمسائل الضرورية، وفق مجلس نوراني.\n\n"
    "عقيدة إسلامية صحيحة."
)

EARLY_GRADES = {
    "playgroup": (PREPLAY_EN, PREPLAY_BN, PREPLAY_AR),
    "play": (PLAY_EN, PLAY_BN, PLAY_AR),
    "nursery": (NURSERY_EN, NURSERY_BN, NURSERY_AR),
}


def apply_forma4(apps, schema_editor=None):
    HomeContent = apps.get_model("content", "HomeContent")
    home = HomeContent.objects.order_by("id").first()
    if home and hasattr(home, "portal_en"):
        home.portal_bn = PORTAL_BN
        home.portal_en = PORTAL_EN
        home.portal_ar = PORTAL_AR
        home.fee_pay_bn = FEE_PAY_BN
        home.fee_pay_en = FEE_PAY_EN
        home.fee_pay_ar = FEE_PAY_AR
        home.uniform_bn = UNIFORM_BN
        home.uniform_en = UNIFORM_EN
        home.uniform_ar = UNIFORM_AR
        home.save()
    Grade = apps.get_model("content", "CurriculumGrade")
    if not hasattr(Grade, "description_ar"):
        return
    for slug, (text_en, text_bn, text_ar) in EARLY_GRADES.items():
        grade = Grade.objects.filter(slug=slug).first()
        if not grade:
            continue
        grade.description_en = text_en
        grade.description_bn = text_bn
        grade.description_ar = text_ar
        grade.save()


KG_BN = (
    "ইংরেজি ভার্সন: মানারাত ঢাকা ইন্টারন্যাশনাল স্কুল (এমডিআইএস) কারিকুলাম অনুসৃত।\n"
    "বাংলা ভার্সন: সরকারি প্রাক-প্রাথমিক কারিকুলাম অনুসরণে।\n\n"
    "প্রি-হিফয বা নাযরা: এক থেকে পাঁচ, অথবা দশ পারা।\n\n"
    "হরফ দিয়ে বাক্য তৈরি (আয়াতের অংশ), আরবিতে।\n\n"
    "বর্ণ দিয়ে ছন্দোদ্ভূত প্রথম অংশ, বাংলায়।\n\n"
    "হরফ দিয়ে প্রচলিত বহুল ব্যবহৃত শব্দভাণ্ডার, ছন্দবিহীন।\n\n"
    "জীবনঘনিষ্ঠ বহুল ব্যবহৃত শব্দ ও বাক্যভাণ্ডার, ভোকাবুলারি শীটে।\n\n"
    "হাদিস মুখস্থ থ্রি ল্যাঙ্গুয়েজেস: ১২ থেকে ১৮, পূর্বের রিভিশনসহ।\n\n"
    "থ্রি ল্যাঙ্গুয়েজেস সূরা মুখস্থ: ফাতেহা, নাছ, ফালাক, ইখলাছ, কাওসার ও আসর।\n\n"
    "জরুরি মাসআলা-মাসায়েল, নূরানী বোর্ডের অনুসরণে।\n\n"
    "ইসলামী সহীহ আকিদা।"
)
KG_EN = (
    "English version: follows the Manarat Dhaka International School (MDIS) curriculum.\n"
    "Bengali version: based on the government pre-primary curriculum.\n\n"
    "Pre-Hifz and Nazra: 1 to 5 paras, or up to 10.\n\n"
    "Constructing sentences using Arabic letters, incorporating segments of Quranic ayat.\n\n"
    "Introductory lessons using letters, accompanied by rhymes, in Bengali.\n\n"
    "Commonly used vocabulary derived from letters, presented without rhymes.\n\n"
    "Vocabulary and sentence structures for everyday, real-life use, provided on vocabulary sheets.\n\n"
    "Memorization of Hadith in three languages: 12 to 18 Hadith, including their respective contexts.\n\n"
    "Memorization of surahs in three languages: Al-Fatihah, An-Nas, Al-Falaq, Al-Ikhlas, Al-Kawthar, and Al-Asr.\n\n"
    "Essential Islamic rulings (masa'il), following the Noorani board.\n\n"
    "Sound Islamic aqeedah."
)
KG_AR = (
    "النسخة الإنجليزية: تتبع منهج مدرسة منارة دكا الدولية.\n"
    "النسخة البنغالية: وفق المنهج الحكومي لمرحلة ما قبل الابتدائي.\n\n"
    "ما قبل الحفظ والنظرة: من جزء واحد إلى خمسة أجزاء، أو حتى عشرة.\n\n"
    "تكوين جمل باستخدام الحروف العربية، مع تضمين أجزاء من الآيات القرآنية.\n\n"
    "دروس تمهيدية تعتمد على الحروف، مصحوبة بأنشيد، باللغة البنغالية.\n\n"
    "مفردات شائعة مشتقة من الحروف، تُقدَّم من غير أناشيد.\n\n"
    "مفردات وتراكيب جمل للحياة اليومية، عبر أوراق المفردات.\n\n"
    "حفظ الحديث بثلاث لغات: من ١٢ إلى ١٨ حديثًا، مع سياق كل منها.\n\n"
    "حفظ السور بثلاث لغات: الفاتحة والناس والفلق والإخلاص والكوثر والعصر.\n\n"
    "الأحكام الشرعية الأساسية، وفق مجلس نوراني.\n\n"
    "عقيدة إسلامية صحيحة."
)

CLASS1_BN = (
    "ইংরেজি ভার্সন: জাতীয় শিক্ষাক্রম ও পাঠ্যপুস্তক বোর্ড, বাংলাদেশ, ইংলিশ ভার্সনের অধীনে।\n"
    "বাংলা ভার্সন: সরকারি প্রাথমিক বিদ্যালয়ের শিক্ষা কারিকুলাম ও সিলেবাস অনুসরণে।\n\n"
    "হরফ দিয়ে বাক্য গঠন (আয়াতের অংশ), আরবিতে।\n\n"
    "বর্ণ দিয়ে থ্রি ল্যাঙ্গুয়েজেস ছন্দোদ্ভূত উভয় অংশ, বাংলা ও ইংরেজিতে।\n\n"
    "জীবনঘনিষ্ঠ প্রয়োজনীয় মৌলিক শব্দ ও বাক্য গঠন, থ্রিএল ভোকাবুলারি শীট।\n\n"
    "নূরানী পদ্ধতিতে সুন্দর হস্তলিপি প্রশিক্ষণ: বাংলা, আরবি, ইংরেজি ও গণিত।\n\n"
    "হাদিস মুখস্থ থ্রি ল্যাঙ্গুয়েজেস: ১৭ থেকে ২৩, বাংলা রেফারেন্সসহ।\n\n"
    "নাযরা সম্পূর্ণ হওয়া সাপেক্ষে ২৯ ও ৩০তম পারা হিফয।\n\n"
    "ইসলামী সহীহ আকিদা ও ফিকহ।\n\n"
    "থ্রি ল্যাঙ্গুয়েজেস সূরা মুখস্থ: সূরা ফাতেহা থেকে ন্যূনতম সূরা ফিল পর্যন্ত।"
)
CLASS1_EN = (
    "English version: following the educational curriculum and syllabus of government primary schools (NCTB English Version).\n"
    "Bangla version: following the educational curriculum and syllabus of government primary schools.\n\n"
    "Forming sentences using Arabic letters, incorporating segments from Quranic verses.\n\n"
    "Three-language rhyming exercises based on letters, presented in both Bengali and English.\n\n"
    "3L vocabulary sheets: essential, practical words and sentence construction for daily life.\n\n"
    "Training in clear handwriting using the Noorani method: Bengali, Arabic, English, and mathematics.\n\n"
    "Memorization of Hadith in three languages, 17 to 23, with references in Bengali.\n\n"
    "Memorization of the 29th and 30th juz, once Nazra is complete.\n\n"
    "Instruction in authentic Islamic aqeedah and fiqh.\n\n"
    "Memorization of surahs in three languages: from Surah Al-Fatihah up to at least Surah Al-Fil."
)
CLASS1_AR = (
    "النسخة الإنجليزية: وفق المنهج الدراسي والمقرر للمدارس الابتدائية الحكومية (النسخة الإنجليزية لمجلس المنهج الوطني).\n"
    "النسخة البنغالية: وفق المنهج الدراسي والمقرر للمدارس الابتدائية الحكومية.\n\n"
    "تكوين جمل باستخدام الحروف العربية، مع تضمين أجزاء من الآيات القرآنية.\n\n"
    "تدريبات إيقاعية بثلاث لغات تعتمد على الحروف، وتُقدَّم بالبنغالية والإنجليزية.\n\n"
    "أوراق مفردات بثلاث لغات: كلمات أساسية عملية، وتكوين جمل للحياة اليومية.\n\n"
    "التدريب على خط واضح وفق الطريقة النورانية: البنغالية والعربية والإنجليزية والرياضيات.\n\n"
    "حفظ الحديث بثلاث لغات، من ١٧ إلى ٢٣، مع المراجع بالبنغالية.\n\n"
    "حفظ الجزأين التاسع والعشرين والثلاثين، بعد إتمام النظرة.\n\n"
    "تعليم العقيدة الإسلامية الصحيحة والفقه.\n\n"
    "حفظ السور بثلاث لغات: من سورة الفاتحة حتى سورة الفيل على الأقل."
)

CLASS2_BN = (
    "ইংরেজি ভার্সন: জাতীয় শিক্ষাক্রম ও পাঠ্যপুস্তক বোর্ড, বাংলাদেশ, ইংলিশ ভার্সনের অধীনে।\n"
    "বাংলা ভার্সন: জাতীয় শিক্ষাক্রম ও পাঠ্যপুস্তক বোর্ড, বাংলাদেশের অধীনে।\n\n"
    "থ্রিএল ছন্দের উভয় অংশের থ্রিএল উদ্ধৃতি, আরবিসহ।\n\n"
    "হরফ বা বর্ণ দিয়ে বহুল প্রচলিত জীবনঘনিষ্ঠ শব্দ ও ভাষ্য গঠন, থ্রিএল।\n\n"
    "হরফ দিয়ে বাক্য (আয়াতের অংশ বা আয়াত), থ্রিএল উদ্ধৃতিসহ, আরবিতে।\n\n"
    "জীবনঘনিষ্ঠ বহুল ব্যবহৃত শব্দ ও বাক্য তৈরি, থ্রিএল ভোকাবুলারি।\n\n"
    "ল্যাঙ্গুয়েজ ক্লাব: আরবি ও ইংরেজি।\n\n"
    "কম্পিউটার ও সায়েন্স ক্লাব।\n\n"
    "রেফারেন্সসহ থ্রিএল হাদিস মুখস্থ: ২৫ থেকে ৩০, এবং পূর্বের হাদিসের রিভিশন।\n\n"
    "ফিকহ ও ইসলামের সহীহ মৌলিক আকিদা, থ্রিএল।\n\n"
    "সূরা মুখস্থ থ্রিএল: চলমান।"
)
CLASS2_EN = (
    "English version: following the National Curriculum and Textbook Board English Version (NCTB), Bangladesh.\n"
    "Bengali version: under the National Curriculum and Textbook Board (NCTB), Bangladesh.\n\n"
    "The 3L approach applied to both parts of the rhythmic recitations, including Arabic excerpts.\n\n"
    "Formation of common, life-relevant words and phrases using individual letters, by the 3L method.\n\n"
    "Construction of sentences, including segments of ayat, using specific letters, with Arabic excerpts.\n\n"
    "Development of vocabulary through frequently used, life-relevant words and sentences, the 3L vocabulary approach.\n\n"
    "Language club: Arabic and English.\n\n"
    "Computer and science club.\n\n"
    "Memorization of 3L Hadith with references, 25 to 30, and a review of the previous Hadith.\n\n"
    "Fiqh and the authentic, fundamental creed of Islam, at the 3L level.\n\n"
    "Memorization of surahs in three languages: in progress."
)
CLASS2_AR = (
    "النسخة الإنجليزية: وفق النسخة الإنجليزية لمجلس المنهج الوطني والكتب المدرسية في بنغلاديش.\n"
    "النسخة البنغالية: تحت إشراف مجلس المنهج الوطني والكتب المدرسية في بنغلاديش.\n\n"
    "تطبيق منهج اللغات الثلاث على شطري التلاوة الإيقاعية، مع مقتطفات عربية.\n\n"
    "تكوين الكلمات والعبارات الشائعة المرتبطة بالحياة باستخدام الحروف المفردة، وفق منهج اللغات الثلاث.\n\n"
    "بناء الجمل، بما في ذلك أجزاء من الآيات، باستخدام حروف محددة، مع مقتطفات عربية.\n\n"
    "تنمية المفردات من خلال كلمات وجمل شائعة ذات صلة بالحياة اليومية، وفق منهج اللغات الثلاث.\n\n"
    "نادي اللغات: العربية والإنجليزية.\n\n"
    "نادي الحاسوب والعلوم.\n\n"
    "حفظ أحاديث اللغات الثلاث مع المراجع، من ٢٥ إلى ٣٠، مع مراجعة الأحاديث السابقة.\n\n"
    "الفقه والعقيدة الإسلامية الصحيحة الأساسية، بمستوى اللغات الثلاث.\n\n"
    "حفظ السور بثلاث لغات: جارٍ."
)

CLASS3_BN = (
    "ইংরেজি ভার্সন: জাতীয় কারিকুলাম ও পাঠ্যপুস্তক বোর্ড, বাংলাদেশ, ইংলিশ ভার্সনের অনুসরণে।\n"
    "বাংলা ভার্সন: জাতীয় কারিকুলাম ও পাঠ্যপুস্তক বোর্ড, বাংলাদেশের অধীনে।\n\n"
    "থ্রিএল কারিকুলাম:\n\n"
    "গণিত ও আরবির ছন্দে উল্লিখিত প্রতিটি আরবি (কোরআনের) শব্দের থ্রিএল উদ্ধৃতি।\n\n"
    "গণিতের ছন্দে উল্লিখিত শব্দ দ্বারা আয়াতের অংশে থ্রিএল।\n\n"
    "হরফ দ্বারা আয়াতাংশের থ্রিএল, রিভিশনসহ ছন্দের প্রথম অংশের শব্দ দিয়ে বাক্য (আয়াত বা আয়াতাংশ)।\n\n"
    "ল্যাঙ্গুয়েজ ক্লাব: বাংলা, আরবি ও ইংরেজি।\n\n"
    "কম্পিউটার ও সায়েন্স ল্যাব।\n\n"
    "থ্রিএল হাদিস মুখস্থ: ন্যূনতম ২৫ থেকে ৩৫টি, পূর্বের রিভিশনসহ।\n\n"
    "জীবনঘনিষ্ঠ শব্দ, বাক্য ও ইসলামিক বাক্যের ভোকাবুলারি, থ্রিএল।\n\n"
    "দৈনন্দিন জীবনে ফিকহ বা জরুরি মাসআলা-মাসায়েল।\n\n"
    "দৈনন্দিন জীবনে বিজ্ঞান।\n\n"
    "ইসলামী মৌলিক সহীহ আকিদা, থ্রিএল।"
)
CLASS3_EN = (
    "English version: following the National Curriculum and Textbook Board (NCTB), Bangladesh.\n"
    "Bangla version: under the National Curriculum and Textbook Board, Bangladesh.\n\n"
    "3L curriculum:\n\n"
    "3L references for every Arabic (Quranic) word mentioned within the rhythmic verses of the mathematics and Arabic lessons.\n\n"
    "The 3L approach applied to segments of ayat, using the specific terms mentioned in the rhythmic patterns.\n\n"
    "3L practice for ayat segments, incorporating a review of the terms from the initial rhythmic patterns, to construct complete sentences or ayat segments.\n\n"
    "Language club: Bengali, Arabic, and English.\n\n"
    "Computer and science lab.\n\n"
    "3L memorization of Hadith: a minimum of 25 to 35, including reviews of those memorized earlier.\n\n"
    "3L vocabulary of words and sentences relevant to daily life, including Islamic terminology.\n\n"
    "Fiqh and the essential masa'il for daily life.\n\n"
    "Science in everyday life.\n\n"
    "3L study of the fundamental, authentic Islamic aqeedah."
)
CLASS3_AR = (
    "النسخة الإنجليزية: وفقًا لمجلس المنهج الوطني والكتب المدرسية في بنغلاديش.\n"
    "النسخة البنغالية: تحت إشراف مجلس المنهج الوطني والكتب المدرسية في بنغلاديش.\n\n"
    "منهج اللغات الثلاث:\n\n"
    "إحالات بثلاث لغات لكل كلمة عربية قرآنية وردت في الأناشيد الإيقاعية لدروس الرياضيات والعربية.\n\n"
    "تطبيق منهج اللغات الثلاث على أجزاء الآيات، باستخدام المصطلحات المذكورة في الأنماط الإيقاعية.\n\n"
    "تدريب بثلاث لغات على أجزاء الآيات، مع مراجعة مصطلحات الأنماط الإيقاعية الأولى، لتكوين جمل كاملة أو أجزاء من الآيات.\n\n"
    "نادي اللغات: البنغالية والعربية والإنجليزية.\n\n"
    "مختبر الحاسوب والعلوم.\n\n"
    "حفظ الأحاديث بثلاث لغات: ما لا يقل عن ٢٥ إلى ٣٥ حديثًا، مع مراجعة ما حُفظ سابقًا.\n\n"
    "مفردات بثلاث لغات للكلمات والجمل المرتبطة بالحياة اليومية، بما في ذلك المصطلحات الإسلامية.\n\n"
    "الفقه والمسائل الضرورية للحياة اليومية.\n\n"
    "العلوم في الحياة اليومية.\n\n"
    "دراسة العقيدة الإسلامية الأساسية الصحيحة بثلاث لغات."
)

LATER_GRADES = {
    "kindergarten": (KG_EN, KG_BN, KG_AR),
    "class-1": (CLASS1_EN, CLASS1_BN, CLASS1_AR),
    "class-2": (CLASS2_EN, CLASS2_BN, CLASS2_AR),
    "class-3": (CLASS3_EN, CLASS3_BN, CLASS3_AR),
}


def apply_forma5(apps, schema_editor=None):
    Grade = apps.get_model("content", "CurriculumGrade")
    if not hasattr(Grade, "description_ar"):
        return
    for slug, (text_en, text_bn, text_ar) in LATER_GRADES.items():
        grade = Grade.objects.filter(slug=slug).first()
        if not grade:
            continue
        grade.description_en = text_en
        grade.description_bn = text_bn
        grade.description_ar = text_ar
        grade.save()


CHIEF_BN = (
    "বিসমিল্লাহির রাহমানির রাহিম,\n\n"
    "পরম করুণাময় ও অসীম দয়ালু আল্লাহর নামে শুরু করছি। আলহামদুলিল্লাহ, সমস্ত প্রশংসা মহান আল্লাহ তাআলার, "
    "যিনি আমাদের সৃষ্টি করেছেন এবং দ্বীনী ও আধুনিক শিক্ষার আলো বিস্তারের সুযোগ করে দিয়েছেন। "
    "দুরুদ ও সালাম বর্ষিত হোক মানবতার শ্রেষ্ঠ শিক্ষক মহানবী হযরত মুহাম্মদ (সা.)-এর প্রতি।\n\n"
    "শিক্ষা কেবল মাত্র কিছু তথ্য মুখস্থ করা বা সার্টিফিকেট অর্জনের নাম নয়, বরং শিক্ষা হলো আধ্যাত্মিক, মানসিক ও নৈতিক বিকাশ। "
    "বর্তমান যুগ প্রযুক্তির যুগ, বিশ্বায়নের যুগ। এই চ্যালেঞ্জিং সময়ে আমাদের সন্তানদের এমনভাবে গড়ে তুলতে হবে "
    "যেন তারা আধুনিক জ্ঞান-বিজ্ঞানে সেরা হওয়ার পাশাপাশি একজন সাচ্চা মুসলিম হিসেবে নিজেদের তৈরি করতে পারে।\n\n"
    "আমরা অত্যন্ত আনন্দের সাথে লক্ষ্য করছি যে, আইডিয়াল গ্লোবাল কুরআনিক স্কুল, রাজশাহী "
    "শুরু থেকেই এই মহান লক্ষ্য বাস্তবায়নে নিরলস কাজ করে যাচ্ছে। এটি কেবল একটি শিক্ষাপ্রতিষ্ঠান নয়, "
    "বরং এটি একটি আদর্শ প্রজন্ম গড়ার বাতিঘর। এখানে ইংলিশ ভার্সন কারিকুলামের মাধ্যমে আন্তর্জাতিক মানের আধুনিক শিক্ষা প্রদানের "
    "পাশাপাশি পবিত্র কুরআন, সুন্নাহ ও ইসলামিক মূল্যবোধের এক চমৎকার সমন্বয় ঘটানো হয়েছে।\n\n"
    "একজন উপদেষ্টা হিসেবে আমার প্রত্যাশা, আমাদের শিক্ষার্থীরা এখান থেকে একদিকে যেমন বিজ্ঞান, গণিত ও ইংরেজি ভাষায় "
    "দক্ষতা অর্জন করে বিশ্বমঞ্চে নেতৃত্ব দেবে, অন্যদিকে তাকওয়া (আল্লাহভীতি), সততা ও উন্নত চরিত্রের মাধ্যমে সমাজের অন্ধকার দূর করবে।\n\n"
    "আমি এই প্রতিষ্ঠানের সম্মানিত গভর্নিং বডি, অধ্যক্ষ, শিক্ষক-শিক্ষিকা এবং কর্মকর্তা-কর্মচারীদের আন্তরিক ধন্যবাদ জানাই, "
    "যাঁদের অক্লান্ত পরিশ্রমে প্রতিষ্ঠানটি এগিয়ে যাচ্ছে। একই সাথে সম্মানিত অভিভাবকদের প্রতি কৃতজ্ঞতা প্রকাশ করছি "
    "আমাদের উপর আস্থা রাখার জন্য। আসুন, আমরা সবাই মিলে আমাদের সন্তানদের দুনিয়া ও আখিরাত—উভয় জাহানের কল্যাণের জন্য যোগ্য করে গড়ে তুলি।\n\n"
    "মহান আল্লাহ আমাদের এই শুভ প্রচেষ্টাকে কবুল করুন এবং প্রতিষ্ঠানটির উত্তরোত্তর সাফল্য দান করুন। আমিন।"
)

CHIEF_AR = (
    "بسم الله الرحمن الرحيم\n\n"
    "أبدأ باسم الله الرحمن الرحيم. الحمد لله رب العالمين الذي خلقنا وأتاح لنا الفرصة لنشر نور التعليم الديني والتعليم الحديث. "
    "والصلاة والسلام على أفضل معلّم للبشرية، النبي الكريم محمد صلى الله عليه وسلم.\n\n"
    "إن التعليم ليس مجرد حفظ بعض المعلومات أو نيل الشهادات، بل هو التطوير الروحي والعقلي والأخلاقي. "
    "إن العصر الحالي هو عصر التكنولوجيا والعولمة. وفي هذا الوقت المليء بالتحديات، يجب علينا تربية أبنائنا "
    "ليكونوا الأفضل في العلوم والمعارف الحديثة، إلى جانب نشأتهم كمسلمين صادقين.\n\n"
    "ونحن نلاحظ ببالغ السرور أن مدرسة آيديال غلوبال القرآنية في راجشاهي تعمل بكل جهد منذ البداية لتحقيق هذا الهدف النبيل. "
    "إنها ليست مجرد مؤسسة تعليمية، بل هي منارة لبناء جيل مثالي. حيث تقدّم تعليمًا حديثًا ذا معايير دولية من خلال المنهج الإنجليزي "
    "(English Version)، مع دمج رائع للقرآن الكريم والسنة النبوية والقيم الإسلامية.\n\n"
    "وبصفتي مستشارًا، فإن تصوري وأملي أن يكتسب طلابنا المهارات في العلوم والرياضيات واللغة الإنجليزية ليقودوا العالم، "
    "وفي الناحية الأخرى يمحون ظلام المجتمع بالتقوى والأمانة والخلق الحسن.\n\n"
    "أتقدم بالشكر الجزيل إلى مجلس الإدارة الموقر والمدير والمعلمين والمعلمات والموظفين في هذه المؤسسة، "
    "الذين تتقدم المؤسسة بفضل جهودهم الدؤوبة. كما أعرب عن امتناني لأولياء الأمور الكرام على ثقتهم بنا. "
    "تعالوا نعمل معًا لنجعل أبناءنا مؤهلين لخير الدنيا والآخرة.\n\n"
    "تقبّل الله جهودنا المباركة، ورزق المؤسسة النجاح والتقدم المستمر. آمين."
)

ADVISOR_AR = (
    "بسم الله الرحمن الرحيم\n\n"
    "الحمد لله رب العالمين، الذي خلقنا، ومنحنا فرصة نشر نور التعليم الديني والتعليم الحديث. "
    "والصلاة والسلام على نبينا محمد ﷺ، خير معلّم للبشرية.\n\n"
    "إن التعليم ليس مجرد حفظ المعلومات أو الحصول على الشهادات، بل هو وسيلة لبناء الإنسان علميًا وعقليًا وأخلاقيًا وروحيًا. "
    "ونحن نعيش في عصر التكنولوجيا والعولمة، ولذلك يجب علينا أن نربي أبناءنا تربية متوازنة، "
    "حتى ينجحوا في العلوم والمعارف الحديثة، وفي الوقت نفسه يكونوا مسلمين صالحين ملتزمين بتعاليم دينهم.\n\n"
    "ويسعدنا كثيرًا أن نرى أن مدرسة آيديال غلوبال القرآنية، القائمة على ثلاث لغات وأربع مهارات، في راجشاهي، "
    "تعمل منذ تأسيسها بجد وإخلاص لتحقيق هذا الهدف النبيل. فهي ليست مجرد مؤسسة تعليمية، بل هي منارة لبناء جيل صالح ومتميز. "
    "وتجمع المدرسة بين التعليم الحديث المتميز من خلال المنهج الإنجليزي، وبين تعليم القرآن الكريم والسنة النبوية والقيم الإسلامية "
    "في صورة جميلة ومتوازنة.\n\n"
    "وبصفتي مستشارًا لهذه المؤسسة، فإنني أتمنى أن يكتسب طلابنا مهارات قوية في العلوم والرياضيات واللغة الإنجليزية والعربية، "
    "وأن يصبحوا قادة ناجحين في المستقبل. وفي الوقت نفسه، نرجو أن يتحلوا بالتقوى والصدق وحسن الأخلاق، "
    "وأن يساهموا في نشر الخير والسلام وإزالة الظلام عن المجتمع.\n\n"
    "وأتقدم بخالص الشكر والتقدير إلى مجلس الإدارة الموقر، ومدير المدرسة، وجميع المعلمين والمعلمات والموظفين والعاملين، "
    "على جهودهم المخلصة في تطوير هذه المؤسسة. كما أتوجه بالشكر الجزيل إلى أولياء الأمور الكرام على ثقتهم ودعمهم لنا.\n\n"
    "فلنعمل جميعًا من أجل بناء جيل صالح وناجح، ينال الخير والسعادة في الدنيا والآخرة.\n\n"
    "نسأل الله تعالى أن يتقبل جهودنا، وأن يوفق هذه المؤسسة لمزيد من النجاح والتقدم، وأن يبارك في أبنائنا وطلابنا.\n\n"
    "آمين يا رب العالمين."
)

SCHOOL_AR = "مستشار، مدرسة آيديال غلوبال القرآنية، راجشاهي"

ADVISOR_SPEECHES = (
    {
        "name_en": "Allama Mufti Mizanur Rahman Sayeed",
        "name_ar": "العلامة المفتي ميزان الرحمن سعيد",
        "role_ar": "المستشار الرئيسي\nمدرسة آيديال غلوبال القرآنية، راجشاهي",
        "bio_bn": CHIEF_BN,
        "bio_ar": CHIEF_AR,
    },
    {
        "name_en": "Professor Dr. Allama Mahmudul Hasan",
        "name_ar": "البروفيسور الدكتور العلامة محمود الحسن",
        "role_ar": "المملكة المتحدة\n" + SCHOOL_AR,
        "bio_ar": ADVISOR_AR,
    },
    {
        "name_en": "Allama Mufti Shamsuddin Zia",
        "name_ar": "العلامة المفتي شمس الدين ضياء",
        "role_ar": "المفتي العام وشيخ الحديث، الجامعة الإسلامية باتيا، شيتاغونغ\n" + SCHOOL_AR,
        "bio_ar": ADVISOR_AR,
    },
    {
        "name_en": "Mawlana Md. Salman Nadwi",
        "name_ar": "المولانا محمد سلمان الندوي",
        "role_ar": "المهتمم، مدرسة دار الرشاد، ميربور، دكا\n" + SCHOOL_AR,
        "bio_ar": ADVISOR_AR,
    },
    {
        "name_en": "Dr. Mawlana Keramat Ali",
        "name_ar": "الدكتور مولانا كرامة علي",
        "role_ar": (
            "المنسق (متقاعد)، جامعة ساوث إيست، دكا\n"
            "معين المهتمم، مدرسة دار الرشاد، ميربور، دكا\n" + SCHOOL_AR
        ),
        "bio_ar": ADVISOR_AR,
    },
    {
        "name_en": "Dr. Md. Anwar Hossain Molla",
        "name_ar": "الدكتور محمد أنور حسين مولا",
        "role_ar": "مدير، مدرسة أُتّر بادّة الإسلامية الكاملة، دكا\n" + SCHOOL_AR,
        "bio_ar": ADVISOR_AR,
    },
    {
        "name_en": "Allama Mufti Obaidullah Hamza",
        "name_ar": "العلامة المفتي عبيد الله حمزة",
        "role_ar": (
            "المدير العام (متقاعد)، الجامعة الإسلامية باتيا، شيتاغونغ\n"
            "المدير المؤسس وشيخ الحديث، جامعة النور العالمية، شيتاغونغ\n" + SCHOOL_AR
        ),
        "bio_ar": ADVISOR_AR,
    },
)


def apply_speeches(apps, schema_editor=None):
    Leader = apps.get_model("content", "Leader")
    if not hasattr(Leader, "bio_ar"):
        return
    for speech in ADVISOR_SPEECHES:
        person = Leader.objects.filter(name_en=speech["name_en"]).first()
        if not person:
            continue
        person.name_ar = speech["name_ar"]
        person.role_ar = speech["role_ar"]
        person.bio_ar = speech["bio_ar"]
        if speech.get("bio_bn"):
            person.bio_bn = speech["bio_bn"]
        person.save()
