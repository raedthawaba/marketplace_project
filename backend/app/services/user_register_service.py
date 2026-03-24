"""
خدمة تسجيل المستخدم
User Registration Service
"""
from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.models.user_model_definition import UserModel, UserStatus
from app.schemas.user_register_request_schema import UserRegisterRequestSchema
from app.schemas.user_response_schema import UserResponseSchema
from app.security.password_hashing_handler import password_handler


class UserRegisterService:
    """خدمة تسجيل المستخدمين"""

    def __init__(self, db: Session):
        self.db = db

    def check_email_exists(self, email: str) -> bool:
        """التحقق من وجود البريد الإلكتروني"""
        user = self.db.query(UserModel).filter(UserModel.email == email.lower()).first()
        return user is not None

    def register_user(self, user_data: UserRegisterRequestSchema) -> UserResponseSchema:
        """تسجيل مستخدم جديد"""
        if self.check_email_exists(user_data.email):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="البريد الإلكتروني مسجل مسبقاً"
            )

        hashed_password = password_handler.hash_password(user_data.password)

        # التاجر والمندوب يبدؤون بـ pending حتى تتم الموافقة
        if user_data.role in ["merchant", "delivery"]:
            initial_status = UserStatus.PENDING.value
            initial_active = False
        else:
            initial_status = UserStatus.APPROVED.value
            initial_active = True

        new_user = UserModel(
            name=user_data.name,
            email=user_data.email.lower(),
            password=hashed_password,
            role=user_data.role,
            status=initial_status,
            is_active=initial_active,
            phone=user_data.phone,
            address=user_data.address,
            store_name=user_data.store_name,
            store_description=user_data.store_description,
            store_address=user_data.store_address,
            vehicle_type=user_data.vehicle_type,
            license_number=user_data.license_number
        )

        self.db.add(new_user)
        self.db.commit()
        self.db.refresh(new_user)

        return UserResponseSchema.model_validate(new_user)


def get_register_service(db: Session) -> UserRegisterService:
    """دالة المصنع لـ UserRegisterService"""
    return UserRegisterService(db)
