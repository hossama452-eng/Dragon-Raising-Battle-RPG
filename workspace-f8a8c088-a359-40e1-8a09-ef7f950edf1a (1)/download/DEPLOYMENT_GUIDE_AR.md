# 🚀 دليل النشر الكامل — RISE A π DRAGON على Pi Network

> دليل خطوة بخطوة بالعربية لنشر اللعبة على Vercel + مشاركتها على Pi Network

---

## 📦 ما لديك جاهزًا الآن

| الملف | الوصف | الموقع |
|---|---|---|
| 🎮 Playable Demo | تطبيق Next.js كامل | محلي على المنصة |
| 📄 GDD PDF | وثيقة تصميم 103 صفحة | `download/RISE_A_PI_DRAGON_GDD.pdf` |
| 🌐 Landing Page | صفحة هبوط HTML ثابتة | `download/landing_page.html` |
| 📧 Pitch Package | 3 رسائل جاهزة للنشر | `download/PI_NETWORK_PITCH.md` |
| 📋 README.md | توثيق المشروع | جذر المشروع |
| ⚙️ vercel.json | إعدادات النشر | جذر المشروع |
| 🔧 .env.example | قالب متغيرات البيئة | جذر المشروع |

---

## 🎯 الخطة الكاملة (4 خطوات)

### الخطوة 1: ارفع الكود على GitHub (5 دقائق)

#### 1.1 أنشئ حساب GitHub (إذا لم يكن لديك)
- اذهب إلى: https://github.com/signup
- أنشئ حسابًا مجانيًا

#### 1.2 أنشئ repository جديد
- اضغط **+** في الزاوية العلوية → **New repository**
- الاسم: `rise-a-pi-dragon`
- الوصف: `AAA Web3 Dragon RPG — Pi Network Flagship`
- Visibility: **Public** (مهم لـ Vercel المجاني)
- ✅ Add a README file
- اضغط **Create repository**

#### 1.3 ارفع الملفات
```bash
# في جهازك (أو استخدم GitHub Desktop للسهولة)
cd rise-a-pi-dragon
git init
git add .
git commit -m "Initial commit: RISE A π DRAGON demo + GDD"
git branch -M main
git remote add origin https://github.com/USERNAME/rise-a-pi-dragon.git
git push -u origin main
```

**أو الأسهل — استخدم GitHub Desktop:**
1. حمّل من: https://desktop.github.com
2. اضغط **File → New Repository**
3. اختر مجلد المشروع
4. اضغط **Publish repository**

---

### الخطوة 2: انشر على Vercel (دقيقتان)

#### 2.1 أنشئ حساب Vercel
- اذهب إلى: https://vercel.com/signup
- سجّل بـ **GitHub** (موصى به) — يربط الحسابين تلقائيًا

#### 2.2 انشر المشروع
1. اذهب إلى: https://vercel.com/new
2. ستجد repository `rise-a-pi-dragon` في القائمة
3. اضغط **Import**
4. الإعدادات ستكون تلقائية (Next.js مكتشف)
5. اضغط **Deploy** ✨

#### 2.3 انتظر 60 ثانية
- Vercel سيبني المشروع تلقائيًا
- ستحصل على رابط مثل: `rise-a-pi-dragon-abc123.vercel.app`
- ✅ اللعبة الآن منشورة على الإنترنت!

#### 2.4 (اختياري) خصّص الرابط
- في Vercel dashboard → **Settings → Domains**
- يمكنك:
  - استخدام subdomain مجاني: `rise-a-pi-dragon.vercel.app`
  - ربط domain خاص بك: `play.riseapipragon.com`

---

### الخطوة 3: انشر الـ Landing Page (اختياري - 1 دقيقة)

الـ Landing Page HTML ثابتة — أخف وأسرع للزوار الذين يريدون فقط معرفة المشروع.

#### الخيار أ: Netlify Drag-and-Drop (الأسهل)
1. اذهب إلى: https://app.netlify.com/drop
2. اسحب ملف `landing_page.html` إلى الصفحة
3. ✅ ستحصل على رابط فورًا مثل: `https://happy-tulip-12345.netlify.app`

#### الخيار ب: GitHub Pages
1. في repository على GitHub
2. اذهب إلى **Settings → Pages**
3. Source: **Deploy from a branch**
4. Branch: `main` / `root`
5. Save — ستحصل على: `https://USERNAME.github.io/rise-a-pi-dragon/`

---

### الخطوة 4: شارك على Pi Network (النشر المجتمعي)

الآن لديك 3 روابط جاهزة:
- 🎮 Demo: `https://your-app.vercel.app`
- 📄 GDD: `https://your-app.vercel.app/RISE_A_PI_DRAGON_GDD.pdf`
- 🌐 Landing: `https://your-landing.netlify.app`

#### 4.1 Pi Chat (المجتمع)
1. افتح تطبيق Pi Network
2. اذهب إلى **Chat** → اختر غرفة عامة نشطة
3. الصق رسالة **Message 2** من ملف `PI_NETWORK_PITCH.md`
4. استبدل `[Your Vercel URL]` برابطك الفعلي

#### 4.2 Pi Network Forum
1. اذهب إلى: https://pinetalks.org (أو المنتدى الرسمي الحالي)
2. أنشئ thread جديد في قسم **Ecosystem Apps**
3. العنوان: `RISE A π DRAGON — AAA Web3 Dragon RPG for Pi Network`
4. الصق رسالة **Message 2** مع تعديلاتك

#### 4.3 Twitter/X
1. افتح: https://twitter.com
2. انشر thread من **Message 3** (8 تغريدات)
3. الهاشتاغات: `#PiNetwork #RiseAPiDragon #Web3Gaming`
4. أضف صورة الغلاف: `demo_trailer_screenshot.png`

#### 4.4 Pi Core Team (التقديم الرسمي)
1. اذهب إلى: https://pinetwork.com (أو developer portal)
2. ابحث عن نموذج **Ecosystem App Submission**
3. استخدم رسالة **Message 1** كـ cover letter
4. أرفق:
   - رابط Demo
   - رابط GDD PDF
   - رابط GitHub repository
5. وقت الإرسال المثالي: الإثنين-الخميس، 9-11 صباحًا UTC

---

## 📊 جدول النشر الزمني المقترح

| اليوم | المهمة | المدة |
|---|---|---|
| **اليوم 1** | GitHub + Vercel + اختبار الروابط | 30 دقيقة |
| **اليوم 2** | Pi Chat + Forum (المجتمع أولاً) | 1 ساعة |
| **اليوم 3** | Twitter thread + screenshots | 1 ساعة |
| **اليوم 4** | انتظار ردود الفعل + تجاوب مع التعليقات | 2 ساعة |
| **اليوم 5-7** | جمع الـ feedback + تعديلات على Demo | 5 ساعات |
| **الأسبوع 2** | التقديم الرسمي لـ Pi Core Team | 1 ساعة |

---

## ⚠️ مشاكل شائعة وحلولها

### المشكلة: "Build failed" على Vercel
**الحل:** تأكد أن `package.json` يحتوي على:
```json
{
  "scripts": {
    "dev": "next dev",
    "build": "next build",
    "start": "next start"
  }
}
```

### المشكلة: الـ PDF لا يفتح
**الحل:** تأكد أن الملف في مجلد `public/` وليس `src/`
```bash
cp RISE_A_PI_DRAGON_GDD.pdf public/
```

### المشكلة: الخطوط لا تظهر
**الحل:** تأكد أن Google Fonts محمّلة في `layout.tsx` (تم بالفعل)

### المشكلة: الـ Demo بطيء
**الحل:** Vercel المجاني كافٍ لـ 1000 زائر/يوم. إذا توقعّت أكثر:
- ارتقِ إلى Vercel Pro ($20/شهر)
- أو استخدم Cloudflare Pages (مجاني بدون حدود)

---

## 💡 نصائح احترافية

### 1. استخدم Custom Domain
- شراء domain من Namecheap أو Cloudflare ($10/سنة)
- مثال: `riseapipragon.com`
- اربطه بـ Vercel في **Settings → Domains**
- يبني الثقة مع Pi Core Team

### 2. أضف Analytics
- أنشئ حساب Plausible أو Umami (مجاني)
- أضف الكود إلى `layout.tsx`
- تابع: كم زائر، من أين، كم وقت البقاء

### 3. سجّل شاشة فيديو
- استخدم Loom (مجاني) لتسجيل 2 دقيقة من اللعب
- أضف الرابط في رسائلك — الفيديو يبيع أكثر من النص

### 4. جهّز Discord Server
- أنشئ سيرفر مجاني على Discord
- قنوات: `#announcements` `#feedback` `#bug-reports` `#pi-network`
- أضف الرابط في كل رسالة — يجمع المجتمع

### 5. توثيق محادثات Pi
- احفظ كل رد من Pi Core Team
- كل تعليق إيجابي من المجتمع = دليل اجتماعي
- استخدمها في التقديم الرسمي

---

## 🎯 المعايير الذهبية للنجاح

✅ **Demo يفتح في أقل من 3 ثوانٍ**
✅ **اللاعب يفقس البيضة في أول 5 دقائق**
✅ **GDD PDF يفتح بدون مشاكل في المتصفح**
✅ **الروابط تعمل على الموبايل (Pi Network audience = mobile-first)**
✅ **الردود على التعليقات خلال 24 ساعة**
✅ **تحديث الـ Demo بناءً على الـ feedback أسبوعيًا**

---

## 📞 الدعم

إذا واجهت أي مشكلة:
1. ارجع إلى ملف `README.md` في المشروع
2. راجع سجل Vercel في Dashboard → **Logs**
3. ابحث في GitHub Issues عن Next.js 16

---

## 🏁 الخلاصة

```
GitHub repo → Vercel deploy → 3 links جاهزة
                ↓
    Pi Chat + Forum (المجتمع)
                ↓
    Twitter thread (الانتشار)
                ↓
    Pi Core Team (التقديم الرسمي)
                ↓
    انتظار الـ feedback + التحسين
                ↓
    إطلاق عالمي بعد 24 شهر 🐉
```

** Forge in the Void · Born to Rise 🐲**

---

*© 2026 Studio Null · RISE A π DRAGON · Pi Network Flagship Title*
