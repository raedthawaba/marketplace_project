"""
خدمة المسؤول
Admin Service
"""
from sqlalchemy.orm import Session
from sqlalchemy import func
from fastapi import HTTPException, status

from app.models.user_model_definition import UserModel, UserStatus
from app.schemas.admin_schemas import (
    UpdateUserStatusSchema,
    UserWithStatsSchema,
    DashboardStatsSchema,
    AdminUserUpdateSchema
)


class AdminService:
    """خدمة المسؤول"""

    def __init__(self, db: Session):
        self.db = db

    def get_all_users(
        self,
        skip: int = 0,
        limit: int = 100,
        role: str = None,
        status: str = None
    ) -> list[UserWithStatsSchema]:
        """الحصول على جميع المستخدمين"""
        query = self.db.query(UserModel)

        if role:
            query = query.filter(UserModel.role == role)
        if status:
            query = query.filter(UserModel.status == status)

        users = query.offset(skip).limit(limit).all()
        return [UserWithStatsSchema.model_validate(user) for user in users]

    def get_user_by_id(self, user_id: int) -> UserModel | None:
        """الحصول على مستخدم بالمعرف"""
        return self.db.query(UserModel).filter(UserModel.id == user_id).first()

    def update_user_status(self, data: UpdateUserStatusSchema) -> UserModel:
        """تحديث حالة المستخدم"""
        user = self.get_user_by_id(data.user_id)

        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="المستخدم غير موجود"
            )

        user.status = data.status

        # تفعيل/إلغاء تفعيل الحساب بناءً على الحالة
        if data.status == UserStatus.APPROVED.value:
            user.is_active = True
        elif data.status == UserStatus.REJECTED.value:
            user.is_active = False
        elif data.status == UserStatus.PENDING.value:
            user.is_active = False

        self.db.commit()
        self.db.refresh(user)

        return user

    def update_user(self, user_id: int, data: AdminUserUpdateSchema) -> UserModel:
        """تحديث بيانات المستخدم"""
        user = self.get_user_by_id(user_id)

        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="المستخدم غير موجود"
            )

        # تحديث الحقول المتوفرة
        update_data = data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(user, field, value)

        self.db.commit()
        self.db.refresh(user)

        return user

    def delete_user(self, user_id: int) -> bool:
        """حذف المستخدم"""
        user = self.get_user_by_id(user_id)

        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="المستخدم غير موجود"
            )

        self.db.delete(user)
        self.db.commit()

        return True

    def get_dashboard_stats(self) -> DashboardStatsSchema:
        """الحصول على إحصائيات لوحة التحكم"""
        total_users = self.db.query(UserModel).filter(UserModel.role == "user").count()
        total_merchants = self.db.query(UserModel).filter(UserModel.role == "merchant").count()
        total_delivery = self.db.query(UserModel).filter(UserModel.role == "delivery").count()

        pending_merchants = self.db.query(UserModel).filter(
            UserModel.role == "merchant",
            UserModel.status == UserStatus.PENDING.value
        ).count()

        pending_delivery = self.db.query(UserModel).filter(
            UserModel.role == "delivery",
            UserModel.status == UserStatus.PENDING.value
        ).count()

        approved_users = self.db.query(UserModel).filter(
            UserModel.status == UserStatus.APPROVED.value
        ).count()

        rejected_users = self.db.query(UserModel).filter(
            UserModel.status == UserStatus.REJECTED.value
        ).count()

        return DashboardStatsSchema(
            total_users=total_users,
            total_merchants=total_merchants,
            total_delivery=total_delivery,
            pending_merchants=pending_merchants,
            pending_delivery=pending_delivery,
            approved_users=approved_users,
            rejected_users=rejected_users
        )


def get_admin_service(db: Session) -> AdminService:
    """دالة المصنع لـ AdminService"""
    return AdminService(db)
