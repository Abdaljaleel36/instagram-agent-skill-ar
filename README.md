# Instagram Agent Skill, النسخة العربية

13 مهارة لإدارة حساب إنستغرام (ريل، كابشن، كاروسيل، ستوري، خطة أسبوعية، تعليقات، ردود، DM، تدقيق، بروفايل، بحث عن الأداء، إعادة تدوير، وإزالة بصمة الذكاء الاصطناعي)، مع أدوات بايثون محلية بتفهم العربي.

**هذا عمل معدّل عن مشروع Jake Schincariol:** https://github.com/Jakeschincariol/instagram-agent-skill (رخصة MIT). الفكرة والبنية والـ26 صيغة هوك وقواعد كل مهارة من عمله. ما أضفناه هو دعم العربي فقط. ملف `LICENSE` الأصلي كما هو، و`NOTICE` فيه التفاصيل.

مجانية، بدون مفاتيح، ما بتتصل بالإنترنت، وما بتنشر ولا بتسجّل دخول لأي حساب. إنت بتنشر بنفسك.

## شو اللي اتغيّر
- `hookscore.py`: بيقيّم الهوك العربي (طول، تحديد، رهان، الكلمة المهمة بالأول، مخاطبة المشاهد)
- `beats.py`: تقسيم السكربت العربي لمقاطع بالثواني
- `caption.py`: فحص الكابشن بهاشتاغات وأرقام وطلبات عمل عربية
- `detect.py` / `humanize.py`: قاموس عبارات "ذكاء اصطناعي" بالعربي ("في عالم اليوم المتسارع"...)
- `swipe.py` + `hooks.json`: 26 صيغة هوك بنماذج عربية وأنماط تصنيف
- `suggest.py`: بيقترح صيغ هوك من 9 أنماط لاحظناها على ريلات عربية عالية المشاهدات — بتعطيه حقائق ريلك وهو بيعبّي الصيغة، وما بيخترع أرقام
- التفاصيل والاختبارات والحدود: [ARABIC.md](ARABIC.md)

## كم هي فعّالة؟ (بصراحة)
- بتلقط الهوكات الضعيفة (تحية، تمهيد، كلام عام): اختبار بسيط على 10 هوكات سيئة كتبتها أنا، نتيجة جيدة، لكن العينة صغيرة.
- **ما بتتنبأ أي هوك رح ينتشر.** على 90 شورت عربي/إنجليزي حقيقي كانت بحدود الصدفة (AUC 0.53)، زي ما بيقول صاحب الأصل عن النسخة الإنجليزية. ثق بمنحنى الاحتفاظ عندك أكتر منها.
- العتبات والقواميس مكتوبة باليد وما انعايرت على عينة عربية مصنفة بشرياً.
- أنماط `suggest.py` التسعة "ملاحظة من ريلات ناجحة، مش مُتحقَّق منها": العينة صغيرة جداً (ريل أو ريلين لكل نمط، من ريلات صاحب الأداة وحسابات عامة مثل ai_bilarabi وtry_applyy)، والمشاهدات بتعتمد على الموضوع والتوقيت وحجم الحساب. درجاته هي نفس قواعد hookscore: "أقل عمومية"، مش "رح ينتشر".

## التركيب
مع Claude Code: انسخ مجلد `skills/` كامل (بما فيه `_ar/`)، وانسخ `templates/voice_ar.md` إلى `~/.claude/instagram/voice.md` وعبّيه. المهارات بتحمل نفس أسماء الأصل (ig-reel...)، فلا تركّب النسختين مع بعض.

الأدوات تشتغل لحالها:
```
python3 skills/ig-reel/hookscore.py --hook "اختبرت 25 قالب مجانية، 17 بس فتحت"
python3 skills/ig-reel/beats.py script.txt --target 30
python3 skills/ig-caption/caption.py caption.txt --keywords "ذكاء اصطناعي"
python3 skills/ig-human/detect.py draft.txt
python3 skills/ig-viral/swipe.py captured.tsv
sh tests/run_ar_tests.sh
```

## الرخصة
MIT. Copyright (c) 2026 Jake Schincariol (الأصل). التعديلات العربية بنفس الرخصة.

---

**English:** an Arabic-aware modified copy of Jake Schincariol's MIT-licensed instagram-agent-skill. Same 13 skills and structure; hookscore, beats, caption lint, detect/humanize and swipe now work on Arabic. English input gives identical output to the original. See ARABIC.md for what changed, what was tested and what is weaker. The hook score separates bad hooks from decent ones; it does not predict which hook will go viral. suggest.py fills nine hook patterns observed (not validated) on high-view Arabic reels; small samples, labelled as such.
