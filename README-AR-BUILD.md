# SideInstaller بالعربية — مشروع كامل جاهز للبناء

**المصدر:** `SideInstaller-main.zip` (المشروع الأصلي المرفق) + `SideInstaller-arabic.zip` (رقعة التعريب المرفقة).

**الإصدار الافتراضي للكود المرفق:** `0.9.0` كما هو معرف في `project.yml`. لا يساوي إصدار ملف IPA السابق `2.2.0`. لا ترفع الإصدار يدويًا بلا سبب.

تم دمج العربية مباشرة في ملفات Swift:

- `ios-app/ArabicStrings.swift`: قاموس يضم 914 ترجمة.
- `ios-app/Localization.swift`: إضافة خيار اللغة العربية وكشف لغة الجهاز العربية.
- `ios-app/SideInstallerApp.swift`: دعم اتجاه RTL.
- `CHANGELOG.md`: توثيق التعديل.
- `validation/`: فحص الترجمات وفحص شكل IPA النهائي.
- `.github/workflows/build-sideinstaller-arabic.yml`: إجراء البناء الآلي من هذا المشروع نفسه.

**نتيجة التحقق في بيئة Linux:** `swiftc` لقاموس الترجمة نجح، و`python3 scripts/check_translations.py` نجح وأظهر Arabic 914/914 دون فقد أو تكرار أو أخطاء متغيرات. تمت قراءة ملفات Swift المعدلة بواسطة محلل Swift دون أخطاء صياغة. لم يجرِ بناء التطبيق بالكامل أو اختباره على iOS: Xcode لا يعمل على Linux/Windows.

## البناء على GitHub من Windows

1. فك ضغط `SideInstaller-Arabic-Source-Ready.zip` في مجلد.
2. أنشئ **مستودع GitHub خاصًا** وفارغًا؛ لا تضع أي كلمة مرور أو شهادات توقيع في المستودع.
3. افتح PowerShell داخل المجلد الذي يحتوي `project.yml`.
4. نفذ الأوامر التالية **كل أمر في سطر منفصل**، مع تغيير الرابط إلى رابط مستودعك:

```powershell
git init
git add -A
git commit -m "Integrate Arabic localization"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/SideInstaller-Arabic.git
git push -u origin main
```

5. من صفحة المستودع: **Actions → Build SideInstaller Arabic (unsigned IPA) → Run workflow**.
6. بعد نجاح التنفيذ افتح **Artifacts** وحمّل `SideInstaller-Arabic-unsigned-IPA` ثم فك ضغطه للحصول على `SideInstaller-Arabic-unsigned.ipa`.
7. **يجب توقيع IPA** باستخدام شهادة وتفويض خاصين بك قبل تثبيته. نتائج إجراءات GitHub ليست دليلًا على أن النسخة تعمل فعليًا على iPhone.

**مهم:** `xcode-27` هو مشغّل macOS يدعم Xcode 27، ويشترط سكربت المصدر iOS SDK 27.1 أو أحدث. إن ظهر خطأ بسبب SDK أو نقص مورد، راجع سجل Actions. يوجد في المشروع Rust core وامتداد Live Activity ويحتاج البناء الأصلي إلى Xcode وRust وXcodeGen. لا تستخدم IPA الناتج مع Apple ID أساسي إلا بعد مراجعة مصدره.

## ملاحظات الترخيص

حقوق SideInstaller الأصلية محفوظة لـ **FrizzleM**، ومستودعه الرسمي: https://github.com/FrizzleM/SideInstaller . هذه حزمة مشتقة من **المصدر المرفق** للاستخدام الشخصي وغير التجاري؛ تتضمن `LICENSE.md` الأصلي، والتعديلات موضحة هنا. لا تعِد نشر النسخ الرسمية من IPA أو تستخدم المشروع تجاريًا دون إذن، وفقًا للترخيص.

تم نقل إجراءات GitHub الأصلية إلى `docs/upstream-workflows-disabled/` لتجنب تفعيل مسارات النشر أو التوقيع الخاصة بالمشروع الرسمي عند رفع هذا المشروع إلى مستودعك.
