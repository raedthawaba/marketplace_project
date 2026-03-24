"""
خدمة نسيت كلمة المرور
Forgot Password Service
"""
import secrets
from datetime import datetime, timedelta, timezone
from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.models.user_model_definition import UserModel
from app.models.password_reset_model import PasswordResetModel
from app.schemas.forgot_password_schema import ResetPasswordRequestSchema
from app.security.password_hashing_handler import password_handler


class ForgotPasswordService:
    """خدمة نسيت كلمة المرور"""

    def __init__(self, db: Session):
        self.db = db

    def get_user_by_email(self, email: str) -> UserModel | None:
        """الحصول على المستخدم بالبريد الإلكتروني"""
        return self.db.query(UserModel).filter(UserModel.email == email.lower()).first()

    def create_reset_token(self, email: str) -> str:
        """إنشاء رمز إعادة التعيين"""
        user = self.get_user_by_email(email)

        if not user:
            # لا نكشف أن البريد غير موجود لأسباب أمنية
            return "reset_token_created"

        # حذف أي رموز سابقة غير مستخدمة
        self.db.query(PasswordResetModel).filter(
            PasswordResetModel.email == email.lower(),
            PasswordResetModel.is_used == False
        ).delete()

        # إنشاء رمز جديد
        token = secrets.token_urlsafe(32)
        expires_at = datetime.now(timezone.utc) + timedelta(hours=24)

        reset_record = PasswordResetModel(
            email=email.lower(),
            token=token,
            expires_at=expires_at
        )

        self.db.add(reset_record)
        self.db.commit()

        return token

    def reset_password(self, reset_data: ResetPasswordRequestSchema) -> bool:
        """إعادة تعيين كلمة المرور"""
        reset_record = self.db.query(PasswordResetModel).filter(
            PasswordResetModel.token == reset_data.token,
            PasswordResetModel.is_used == False
        ).first()

        if not reset_record:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="رمز إعادة التعيين غير صالح أو منتهي الصلاحية"
            )

        if reset_record.expires_at < datetime.now(timezone.utc):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="رمز إعادة التعيين منتهي الصلاحية"
            )

        user = self.get_user_by_email(reset_record.email)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="المستخدم غير موجود"
            )

        # تحديث كلمة المرور
        user.password = password_handler.hash_password(reset_data.new_password)
        reset_record.is_used = True

        self.db.commit()

        return True

    def change_password(self, user_id: int, current_password: str, new_password: str) -> bool:
        """تغيير كلمة المرور للمستخدم الحالي"""
        user = self.db.query(UserModel).filter(UserModel.id == user_id).first()

        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="المستخدم غير موجود"
            )

        if not password_handler.verify_password(current_password, user.password):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="كلمة المرور الحالية غير صحيحة"
            )

        user.password = password_handler.hash_password(new_password)
        self.db.commit()

        return True


def get_forgot_password_service(db: Session) -> ForgotPasswordService:
    """دالة المصنع لـ ForgotPasswordService"""
    return ForgotPasswordService(db)
