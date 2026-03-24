"""
مسار تحديث الملف الشخصي
User Profile Update API Route
"""
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import Optional

from app.database.database_session_manager import get_database_session
from app.schemas.user_response_schema import UserResponseSchema
from app.schemas.user_register_request_schema import UserRegisterRequestSchema
from app.services.user_get_current_service import UserGetCurrentService
from app.dependencies.auth_dependency_handler import get_current_user_id
from app.models.user_model_definition import UserModel

router = APIRouter(prefix="/users", tags=["الملف الشخصي"])


class UserUpdateSchema(UserRegisterRequestSchema):
    """مخطط تحديث الملف الشخصي (كل الحقول اختيارية)"""
    name: Optional[str] = None
    email: Optional[str] = None
    password: Optional[str] = None
    role: Optional[str] = None


@router.put(
    "/profile",
    response_model=UserResponseSchema,
    status_code=status.HTTP_200_OK,
    summary="تحديث الملف الشخصي",
    description="تحديث بيانات المستخدم الحالي"
)
def update_profile(
    data: UserUpdateSchema,
    user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_database_session)
) -> UserResponseSchema:
    """
    تحديث الملف الشخصي

    الحقول اختيارية - سيتم تحديث الحقول المقدمة فقط
    """
    user = db.query(UserModel).filter(UserModel.id == user_id).first()

    if not user:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="المستخدم غير موجود")

    # تحديث الحقول المتوفرة
    update_data = data.model_dump(exclude_unset=True)

    if "email" in update_data:
        from app.security.password_hashing_handler import password_handler
        # التحقق من عدم وجود البريد لآخر
        existing = db.query(UserModel).filter(
            UserModel.email == update_data["email"].lower(),
            UserModel.id != user_id
        ).first()
        if existing:
            from fastapi import HTTPException
            raise HTTPException(status_code=400, detail="البريد الإلكتروني مستخدم")
        update_data["email"] = update_data["email"].lower()

    if "password" in update_data and update_data["password"]:
        from app.security.password_hashing_handler import password_handler
        update_data["password"] = password_handler.hash_password(update_data["password"])

    for field, value in update_data.items():
        setattr(user, field, value)

    db.commit()
    db.refresh(user)

    return UserResponseSchema.model_validate(user)
