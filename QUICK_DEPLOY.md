# 🚀 خطوات النشر السريعة (بسيطة جداً)

## ✅ أنت جاهز 90%!

---

## 📋 الخطوات الأخيرة:

### **1️⃣ أضف GitHub Secrets (5 دقائق)**

اذهب إلى مستودعك على GitHub:

```
Settings → Secrets and variables → Actions → New repository secret
```

أضف هذه 4 secrets:

| اسم السر | نوع القيمة | الحصول عليها من |
|---|---|---|
| `GROQ_API_KEY` | API Key من Groq | https://console.groq.com/ |
| `PEXELS_API_KEY` | API Key من Pexels | https://www.pexels.com/api/ |
| `YOUTUBE_CLIENT_ID` | OAuth Client ID | Google Cloud Console |
| `YOUTUBE_CLIENT_SECRET` | OAuth Client Secret | Google Cloud Console |

**⚠️ تحذير:** لا تشارك هذه المفاتيح علناً! فقط في GitHub Secrets!

---

## 🔄 **2️⃣ ادفع الكود (push)**

```bash
# في Terminal:
git add .
git commit -m "Deploy cloud video generator - remove secrets"
git push -u origin main
```

---

## 3️⃣ **اختبر الـ Workflow (اختياري)**

اذهب إلى مستودعك:
```
Actions → YouTube Shorts Auto-Publisher → Run workflow
```

---

## 4️⃣ **انتظر النتائج ✅**

- ستجد الفيديو على قناتك بـ YouTube تلقائياً
- أو اذهب `Actions` لمشاهدة السجلات
- الفيديوات ستُنشر يومياً في 9 صباحاً UTC

---

## 🎬 ماذا يحدث؟

```
GitHub Actions يومياً:
  1. ينشئ سكريبت بـ Groq (سريع جداً)
  2. يولد صور
  3. ينتج صوت بـ Edge-TTS
  4. يجمع الفيديو
  5. ينشره على YouTube تلقائياً! 🎉
```

---

## 📁 الملفات المهمة:

✅ `.env` - مفاتيحك محلياً (لا تشارك!)  
✅ `client_secrets.json` - YouTube OAuth (لا تشارك!)  
✅ `.github/workflows/auto-publish.yml` - الجدول اليومي  
✅ `src/cloud_runner.py` - برنامج الأتمتة  

---

## ⚠️ تذكر:

- **جميع المفاتيح في `.env` و `client_secrets.json`** (في `.gitignore` - لا تُرفع)
- **أضفها إلى GitHub Secrets بدلاً من إرسالها مع الكود**
- انتظر 5 دقائق بعد إضافة GitHub Secrets
- الفيديو الأول قد يأخذ 30-40 دقيقة

---

## ❓ هل واجهت مشكلة؟

| المشكلة | الحل |
|---|---|
| Secrets لا تعمل | انتظر 5 دقائق وشغّل الـ workflow يدويًا |
| "FFmpeg not found" | Workflow يثبته تلقائياً |
| Upload يفشل | تأكد YouTube Channel يقبل uploads |

---

**بهذا انتهيت! 🎉 الآن أنت لديك:**

✨ YouTube Shorts generator ذكي  
🚀 نشر يومي تلقائي  
💰 مجاني 100%  
⚡ سريع (Groq)  
🔐 آمن (Secrets)  

**ابدأ الآن - فقط اتبع الخطوات أعلاه!**
