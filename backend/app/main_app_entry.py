"""
نقطة دخول التطبيق الرئيسية
Marketplace API - Main Application Entry Point
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config.app_config_settings import settings
from app.database.database_connection import create_database_tables
from app.models.user_model_definition import UserModel
from app.models.password_reset_model import PasswordResetModel
from app.database.database_session_manager import get_database_session
from app.security.password_hashing_handler import password_handler

# استيراد المسارات
from app.api.user_register_api_route import router as register_router
from app.api.user_login_api_route import router as login_router
from app.api.user_get_current_api_route import router as current_user_router
from app.api.forgot_password_api_route import router as forgot_password_router
from app.api.admin_api_route import router as admin_router
from app.api.user_update_api_route import router as user_update_router
from app.api.request_api_route import router as request_router


def create_application() -> FastAPI:
    """دالة إنشاء التطبيق"""
    application = FastAPI(
        title=settings.APP_NAME,
        version=settings.APP_VERSION,
        description="## سوق - نظام إدارة السوق",
        docs_url="/docs",
        redoc_url="/redoc",
        openapi_url="/openapi.json"
    )

    application.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    application.include_router(register_router, prefix=settings.API_V1_PREFIX)
    application.include_router(login_router, prefix=settings.API_V1_PREFIX)
    application.include_router(current_user_router, prefix=settings.API_V1_PREFIX)
    application.include_router(forgot_password_router, prefix=settings.API_V1_PREFIX)
    application.include_router(admin_router, prefix=settings.API_V1_PREFIX)
    application.include_router(user_update_router, prefix=settings.API_V1_PREFIX)
    application.include_router(request_router, prefix=settings.API_V1_PREFIX)

    return application


# إنشاء تطبيق
application = create_application()


def create_admin_user():
    """إنشاء حساب المسؤول الافتراضي"""
    db = next(get_database_session())
    try:
        admin = db.query(UserModel).filter(UserModel.email == "admin@gmail.com").first()
        if not admin:
            admin = UserModel(
                name="المسؤول",
                email="admin@gmail.com",
                password=password_handler.hash_password("admin123"),
                role="admin",
                status="approved",
                is_active=True
            )
            db.add(admin)
            db.commit()
            print("✅ تم إنشاء حساب المسؤول بنجاح!")
        else:
            print("ℹ️  حساب المسؤول موجود مسبقاً")
    except Exception as e:
        print(f"❌ خطأ في إنشاء حساب المسؤول: {e}")
        db.rollback()
    finally:
        db.close()


@application.on_event("startup")
async def startup_event():
    """إنشاء جداول قاعدة البيانات عند البدء"""
    create_database_tables()
    create_admin_user()
    print(f"✅ {settings.APP_NAME} بدأ بنجاح!")


@application.get("/", tags=["الصحة"])
async def root():
    return {"name": settings.APP_NAME, "version": settings.APP_VERSION, "status": "running"}


@application.get("/health", tags=["الصحة"])
async def health_check():
    return {"status": "healthy"}