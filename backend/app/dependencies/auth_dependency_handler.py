"""
معالج المصادقة
Authentication Dependency Handler
"""
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

from app.database.database_session_manager import get_database_session
from app.security.jwt_token_generator import jwt_generator
from app.models.user_model_definition import UserModel, UserRole

# مخطط HTTP Bearer
security = HTTPBearer()


def get_current_user_id(
    credentials: HTTPAuthorizationCredentials = Depends(security)
) -> int:
    """استخراج والتحقق من معرف المستخدم من رمز JWT"""
    token = credentials.credentials

    payload = jwt_generator.verify_token(token)

    if not payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="الرمز غير صالح أو منتهي الصلاحية",
            headers={"WWW-Authenticate": "Bearer"}
        )

    user_id = jwt_generator.get_user_id_from_token(token)

    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="تعذر التحقق من الرمز",
            headers={"WWW-Authenticate": "Bearer"}
        )

    return user_id


def get_current_user_role(
    credentials: HTTPAuthorizationCredentials = Depends(security)
) -> str:
    """استخراج دور المستخدم من رمز JWT"""
    token = credentials.credentials
    role = jwt_generator.get_role_from_token(token)

    if not role:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="تعذر التحقق من الدور",
            headers={"WWW-Authenticate": "Bearer"}
        )

    return role


def get_current_active_user(
    user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_database_session)
) -> UserModel:
    """الحصول على المستخدم النشط الحالي"""
    user = db.query(UserModel).filter(UserModel.id == user_id).first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="المستخدم غير موجود"
        )

    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="الحساب غير مفعل"
        )

    return user


# تبعيات التحكم بالدور
def require_admin_role(role: str = Depends(get_current_user_role)) -> str:
    """يتطلب دور المسؤول"""
    if role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="يتطلب دور المسؤول"
        )
    return role


def require_merchant_role(role: str = Depends(get_current_user_role)) -> str:
    """يتطلب دور التاجر"""
    if role != "merchant":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="يتطلب دور التاجر"
        )
    return role


def require_delivery_role(role: str = Depends(get_current_user_role)) -> str:
    """يتطلب دور مندوب التوصيل"""
    if role != "delivery":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="يتطلب دور مندوب التوصيل"
        )
    return role
