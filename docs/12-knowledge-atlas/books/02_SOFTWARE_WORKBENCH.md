# جلد دوم: مهندسی نرم‌افزار و Workbench

## 1. اصل سازمان‌دهی
مخزن باید یک مرجع canonical، نقشه سورس، مدل داده، قرارداد API، تصمیم معماری، نقشه راه، آزمون و گزارش انتشار داشته باشد. سندهای تکراری یا handoffهای متعدد نباید بدون ثبت نسخه با هم ادغام شوند.

## 2. معماری
اسناد JARYAN معماری local-first و قابل ممیزی را پیشنهاد می‌کنند. Modular Monolith با قراردادهای صریح و Adapterها نقطه شروع مناسب‌تری از شکستن زودهنگام سامانه به ریزخدمت‌هاست. مرز سرویس‌ها باید از نیاز عملیاتی، امنیتی، مقیاس یا تیم ناشی شود.

## 3. چرخه مهندسی
Discovery → Requirements → Architecture → Implementation → Verification → Release → Handoff. هر مرحله خروجی قابل بازرسی و معیار پذیرش دارد. کد تولیدشده، build موفق یا ادعای عامل به‌تنهایی اثبات رفتار صحیح نیست.

## 4. توسعه محلی و آفلاین
لایه‌های ذخیره‌سازی، صف عملیات، API محلی، افزونه‌ها، موتور اجرا و UI باید مستقل باشند. وابستگی اینترنتی باید آشکار و قابل جایگزینی باشد. همگام‌سازی نیازمند سیاست تعارض، نسخه‌بندی و ثبت منشأ است.

## 5. حکمرانی مخزن
- حفظ فایل‌های اصلی و تاریخچه.
- نام‌گذاری canonical برای اسناد جاری.
- ثبت ADR برای تصمیم‌های اثرگذار.
- آزمون واحد، یکپارچه و end-to-end.
- release gate و rollback.
- ثبت محدودیت‌ها و بدهی فنی.

## منابع اصلی
- `MD/JARYAN_FullStack_Agent_Operating_Manual_1.0_FA.md`
- `MD/AI_Lifecycle_Product_Engineering.md`
- `MD/ARCHITECTURE.fa.md`
- `MD/target-architecture.md`
- `MD/LOCAL_MVP_ARCHITECTURE.md`
- `MD/LOCAL_API_CONTRACT.md`
- `MD/PLUGIN-ORCHESTRATION.md`
- `MD/GitSLCTR_Repository_Audit_2026-11-06.md`
- `MD/YEKSOO_LIBRARY_DEEP_AUDIT_2026-12-03.md`
