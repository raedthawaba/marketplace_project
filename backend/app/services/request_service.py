"""
خدمة إدارة الطلبات
Request Management Service
"""
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from datetime import datetime, timezone

from app.models.user_model_definition import UserModel, UserStatus
from app.models.request_model import StoreRequestModel, DeliveryRequestModel, RequestStatus


class RequestService:
    """خدمة إدارة الطلبات"""

    def __init__(self, db: Session):
        self.db = db

    # ==================== طلبات المتاجر ====================

    def create_store_request(
        self,
        user_id: int,
        store_name: str,
        store_description: str,
        store_address: str,
        owner_name: str,
        owner_phone: str,
        owner_email: str
    ) -> StoreRequestModel:
        """إنشاء طلب متجر جديد"""

        # التحقق من عدم وجود طلب سابق
        existing_request = self.db.query(StoreRequestModel).filter(
            StoreRequestModel.user_id == user_id
        ).first()

        if existing_request:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="لديك طلب متجر سابق. يرجى انتظار قرار الإدارة."
            )

        # إنشاء الطلب
        store_request = StoreRequestModel(
            user_id=user_id,
            store_name=store_name,
            store_description=store_description,
            store_address=store_address,
            owner_name=owner_name,
            owner_phone=owner_phone,
            owner_email=owner_email,
            status=RequestStatus.PENDING.value
        )

        # تحديث حالة المستخدم
        user = self.db.query(UserModel).filter(UserModel.id == user_id).first()
        if user:
            user.status = UserStatus.PENDING.value
            user.is_active = False
            user.role = "merchant"
            user.store_name = store_name
            user.store_description = store_description
            user.store_address = store_address

        self.db.add(store_request)
        self.db.commit()
        self.db.refresh(store_request)

        return store_request

    def get_store_requests(self, status_filter: str = None) -> list:
        """الحصول على جميع طلبات المتاجر"""
        query = self.db.query(StoreRequestModel)

        if status_filter:
            query = query.filter(StoreRequestModel.status == status_filter)

        return query.order_by(StoreRequestModel.created_at.desc()).all()

    def get_store_request_by_user(self, user_id: int) -> StoreRequestModel | None:
        """الحصول على طلب متجر مستخدم محدد"""
        return self.db.query(StoreRequestModel).filter(
            StoreRequestModel.user_id == user_id
        ).first()

    def approve_store_request(
        self,
        request_id: int,
        admin_id: int
    ) -> StoreRequestModel:
        """الموافقة على طلب متجر"""
        request = self.db.query(StoreRequestModel).filter(
            StoreRequestModel.id == request_id
        ).first()

        if not request:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="الطلب غير موجود"
            )

        if request.status != RequestStatus.PENDING.value:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="تم معالجة هذا الطلب مسبقاً"
            )

        # تحديث الطلب
        request.status = RequestStatus.APPROVED.value
        request.reviewed_at = datetime.now(timezone.utc)
        request.reviewed_by = admin_id

        # تحديث المستخدم
        user = self.db.query(UserModel).filter(UserModel.id == request.user_id).first()
        if user:
            user.status = UserStatus.APPROVED.value
            user.is_active = True

        self.db.commit()
        self.db.refresh(request)

        return request

    def reject_store_request(
        self,
        request_id: int,
        admin_id: int,
        reason: str
    ) -> StoreRequestModel:
        """رفض طلب متجر"""
        request = self.db.query(StoreRequestModel).filter(
            StoreRequestModel.id == request_id
        ).first()

        if not request:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="الطلب غير موجود"
            )

        if request.status != RequestStatus.PENDING.value:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="تم معالجة هذا الطلب مسبقاً"
            )

        # تحديث الطلب
        request.status = RequestStatus.REJECTED.value
        request.rejection_reason = reason
        request.reviewed_at = datetime.now(timezone.utc)
        request.reviewed_by = admin_id

        # تحديث المستخدم
        user = self.db.query(UserModel).filter(UserModel.id == request.user_id).first()
        if user:
            user.status = UserStatus.REJECTED.value
            user.is_active = False

        self.db.commit()
        self.db.refresh(request)

        return request

    # ==================== طلبات التوصيل ====================

    def create_delivery_request(
        self,
        user_id: int,
        vehicle_type: str,
        vehicle_model: str,
        vehicle_color: str,
        vehicle_plate: str,
        license_number: str,
        full_name: str,
        phone: str,
        email: str,
        experience_years: int = None,
        working_hours: str = None,
        service_areas: str = None
    ) -> DeliveryRequestModel:
        """إنشاء طلب توصيل جديد"""

        # التحقق من عدم وجود طلب سابق
        existing_request = self.db.query(DeliveryRequestModel).filter(
            DeliveryRequestModel.user_id == user_id
        ).first()

        if existing_request:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="لديك طلب توصيل سابق. يرجى انتظار قرار الإدارة."
            )

        # إنشاء الطلب
        delivery_request = DeliveryRequestModel(
            user_id=user_id,
            vehicle_type=vehicle_type,
            vehicle_model=vehicle_model,
            vehicle_color=vehicle_color,
            vehicle_plate=vehicle_plate,
            license_number=license_number,
            full_name=full_name,
            phone=phone,
            email=email,
            experience_years=experience_years,
            working_hours=working_hours,
            service_areas=service_areas,
            status=RequestStatus.PENDING.value
        )

        # تحديث المستخدم
        user = self.db.query(UserModel).filter(UserModel.id == user_id).first()
        if user:
            user.status = UserStatus.PENDING.value
            user.is_active = False
            user.role = "delivery"
            user.vehicle_type = vehicle_type
            user.license_number = license_number

        self.db.add(delivery_request)
        self.db.commit()
        self.db.refresh(delivery_request)

        return delivery_request

    def get_delivery_requests(self, status_filter: str = None) -> list:
        """الحصول على جميع طلبات التوصيل"""
        query = self.db.query(DeliveryRequestModel)

        if status_filter:
            query = query.filter(DeliveryRequestModel.status == status_filter)

        return query.order_by(DeliveryRequestModel.created_at.desc()).all()

    def get_delivery_request_by_user(self, user_id: int) -> DeliveryRequestModel | None:
        """الحصول على طلب توصيل مستخدم محدد"""
        return self.db.query(DeliveryRequestModel).filter(
            DeliveryRequestModel.user_id == user_id
        ).first()

    def approve_delivery_request(
        self,
        request_id: int,
        admin_id: int
    ) -> DeliveryRequestModel:
        """الموافقة على طلب توصيل"""
        request = self.db.query(DeliveryRequestModel).filter(
            DeliveryRequestModel.id == request_id
        ).first()

        if not request:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="الطلب غير موجود"
            )

        if request.status != RequestStatus.PENDING.value:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="تم معالجة هذا الطلب مسبقاً"
            )

        # تحديث الطلب
        request.status = RequestStatus.APPROVED.value
        request.reviewed_at = datetime.now(timezone.utc)
        request.reviewed_by = admin_id

        # تحديث المستخدم
        user = self.db.query(UserModel).filter(UserModel.id == request.user_id).first()
        if user:
            user.status = UserStatus.APPROVED.value
            user.is_active = True

        self.db.commit()
        self.db.refresh(request)

        return request

    def reject_delivery_request(
        self,
        request_id: int,
        admin_id: int,
        reason: str
    ) -> DeliveryRequestModel:
        """رفض طلب توصيل"""
        request = self.db.query(DeliveryRequestModel).filter(
            DeliveryRequestModel.id == request_id
        ).first()

        if not request:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="الطلب غير موجود"
            )

        if request.status != RequestStatus.PENDING.value:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="تم معالجة هذا الطلب مسبقاً"
            )

        # تحديث الطلب
        request.status = RequestStatus.REJECTED.value
        request.rejection_reason = reason
        request.reviewed_at = datetime.now(timezone.utc)
        request.reviewed_by = admin_id

        # تحديث المستخدم
        user = self.db.query(UserModel).filter(UserModel.id == request.user_id).first()
        if user:
            user.status = UserStatus.REJECTED.value
            user.is_active = False

        self.db.commit()
        self.db.refresh(request)

        return request

    # ==================== الإحصائيات ====================

    def get_request_stats(self) -> dict:
        """الحصول على إحصائيات الطلبات"""
        pending_merchants = self.db.query(StoreRequestModel).filter(
            StoreRequestModel.status == RequestStatus.PENDING.value
        ).count()

        approved_merchants = self.db.query(StoreRequestModel).filter(
            StoreRequestModel.status == RequestStatus.APPROVED.value
        ).count()

        rejected_merchants = self.db.query(StoreRequestModel).filter(
            StoreRequestModel.status == RequestStatus.REJECTED.value
        ).count()

        pending_delivery = self.db.query(DeliveryRequestModel).filter(
            DeliveryRequestModel.status == RequestStatus.PENDING.value
        ).count()

        approved_delivery = self.db.query(DeliveryRequestModel).filter(
            DeliveryRequestModel.status == RequestStatus.APPROVED.value
        ).count()

        rejected_delivery = self.db.query(DeliveryRequestModel).filter(
            DeliveryRequestModel.status == RequestStatus.REJECTED.value
        ).count()

        return {
            "merchants": {
                "pending": pending_merchants,
                "approved": approved_merchants,
                "rejected": rejected_merchants,
                "total": pending_merchants + approved_merchants + rejected_merchants
            },
            "delivery": {
                "pending": pending_delivery,
                "approved": approved_delivery,
                "rejected": rejected_delivery,
                "total": pending_delivery + approved_delivery + rejected_delivery
            },
            "total_pending": pending_merchants + pending_delivery,
            "total_approved": approved_merchants + approved_delivery,
            "total_rejected": rejected_merchants + rejected_delivery
        }


def get_request_service(db: Session) -> RequestService:
    """دالة المصنع لـ RequestService"""
    return RequestService(db)
