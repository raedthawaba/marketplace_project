"""
خدمة الحصول على المستخدم الحالي
Get Current User Service
"""
from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.models.user_model_definition import UserModel
from app.schemas.user_response_schema import UserResponseSchema


class UserGetCurrentService:
    """خدمة الحصول على المستخدم الحالي"""

    def __init__(self, db: Session):
        self.db = db

    def get_user_by_id(self, user_id: int) -> UserModel | None:
        """الحصول على المستخدم بالمعرف"""
        return self.db.query(UserModel).filter(UserModel.id == user_id).first()

    def get_current_user(self, user_id: int) -> UserResponseSchema:
        """الحصول على بيانات المستخدم الحالي"""
        user = self.get_user_by_id(user_id)

        if not user:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="المستخدم غير موجود")

        if not user.is_active:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="الحساب غير مفعل")

        return UserResponseSchema.model_validate(user)


def get_current_user_service(db: Session) -> UserGetCurrentService:
    """دالة المصنع لـ UserGetCurrentService"""
    return UserGetCurrentService(db)
