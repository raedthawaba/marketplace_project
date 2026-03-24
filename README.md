# سوق - نظام إدارة السوق

## 📋 نظرة عامة

هذا المشروع هو نظام متكامل لإدارة السوق يتضمن:
- **Backend**: API بـ FastAPI مع نظام مصادقة متكامل
- **Frontend**: واجهة مستخدم عربية بتصميم عصري

## ✨ الميزات

### نظام المستخدمين
- ✅ تسجيل كعميل
- ✅ تسجيل كتاجر (يحتاج موافقة الإدارة)
- ✅ تسجيل كمندوب توصيل (يحتاج موافقة الإدارة)
- ✅ تسجيل دخول/خروج
- ✅ نسيت كلمة المرور
- ✅ تغيير كلمة المرور

### لوحة تحكم المسؤول
- ✅ إحصائيات شاملة
- ✅ إدارة المستخدمين
- ✅ الموافقة/رفض التجار
- ✅ الموافقة/رفض مندوبي التوصيل
- ✅ عرض تفاصيل المستخدمين

### الأمان
- ✅ تشفير كلمات المرور (bcrypt)
- ✅ رموز JWT للمصادقة
- ✅ تحكم بالدور (RBAC)

## 🚀 التشغيل

### Backend

```bash
# انتقل إلى مجلد Backend
cd backend

# ثبّت المكتبات
pip install -r requirements.txt

# شغّل الخادم
uvicorn app.main_app_entry:app --reload
```

الخادم سيبدأ على: http://localhost:8000

### Frontend

```bash
# انتقل إلى مجلد Frontend
cd frontend

# ثبّت المكتبات
npm install

# شغّل في وضع التطوير
npm run dev
```

الواجهة ستبدأ على: http://localhost:5173

## 👤 بيانات المسؤول

```
البريد: admin@gmail.com
كلمة المرور: admin123
```

## 📁 هيكل المشروع

```
marketplace_project/
├── backend/
│   ├── app/
│   │   ├── api/              # مسارات API
│   │   ├── config/          # الإعدادات
│   │   ├── database/         # قاعدة البيانات
│   │   ├── dependencies/     # التبعيات
│   │   ├── models/          # نماذج البيانات
│   │   ├── schemas/         # مخططات التحقق
│   │   ├── security/        # الأمان
│   │   ├── services/        # خدمات الأعمال
│   │   └── main_app_entry.py
│   └── requirements.txt
│
└── frontend/
    ├── src/
    │   ├── pages/           # صفحات React
    │   ├── context/         # React Context
    │   ├── services/        # خدمات API
    │   ├── App.tsx          # المكون الرئيسي
    │   └── index.css        # الأنماط
    └── package.json
```

## 🔗 API Endpoints

### المصادقة
- `POST /api/v1/auth/register` - تسجيل مستخدم جديد
- `POST /api/v1/auth/login` - تسجيل الدخول
- `POST /api/v1/auth/forgot-password` - نسيت كلمة المرور
- `POST /api/v1/auth/reset-password` - إعادة تعيين كلمة المرور
- `POST /api/v1/auth/change-password` - تغيير كلمة المرور

### المستخدم
- `GET /api/v1/users/me` - بيانات المستخدم الحالي
- `PUT /api/v1/users/profile` - تحديث الملف الشخصي

### الإدارة
- `GET /api/v1/admin/dashboard/stats` - إحصائيات لوحة التحكم
- `GET /api/v1/admin/users` - جميع المستخدمين
- `GET /api/v1/admin/users/{id}` - مستخدم محدد
- `PUT /api/v1/admin/users/{id}/status` - تحديث حالة المستخدم
- `DELETE /api/v1/admin/users/{id}` - حذف مستخدم
- `GET /api/v1/admin/pending/merchants` - التجار المنتظرين
- `GET /api/v1/admin/pending/delivery` - مندوب التوصيل المنتظرين

## 📝 ملاحظات

1. **التجار والمندوبون**: يبدأ حسابهم بـ "قيد المراجعة" ويحتاج موافقة المسؤول
2. **العملاء**: يتم تفعيلهم فوراً عند التسجيل
3. **الـ API**: يعمل على بورت 8000 والـ Frontend على بورت 5173
4. **قاعدة البيانات**: SQLite تُنشأ تلقائياً عند تشغيل الخادم

## 🔧 التخصيص

### تغيير إعدادات قاعدة البيانات
عدّل `DATABASE_URL` في `app/config/app_config_settings.py`

### تغيير إعدادات JWT
عدّل `JWT_SECRET_KEY` و `JWT_ACCESS_TOKEN_EXPIRE_MINUTES` في نفس الملف

## 📄 الرخصة
MIT License
