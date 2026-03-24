"""
مسارات إدارة الطلبات
Request API Routes
"""
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import Optional, List

from app.database.database_session_manager import get_database_session
from app.services.request_service import RequestService
from app.dependencies.auth_dependency_handler import get_current_user_id, require_admin_role
from pydantic import BaseModel, Field


# ==================== المخططات ====================

class StoreRequestCreateSchema(BaseModel):
    """مخطط إنشاء طلب متجر"""
    store_name: str = Field(..., description="اسم المتجر")
    store_description: str = Field(..., description="وصف المتجر")
    store_address: str = Field(..., description="عنوان المتجر")
    owner_name: str = Field(..., description="اسم صاحب المتجر")
    owner_phone: Optional[str] = Field(None, description="رقم هاتف صاحب المتجر")
    owner_email: str = Field(..., description="بريد صاحب المتجر")


class StoreRequestResponseSchema(BaseModel):
    """مخطط استجابة طلب متجر"""
    id: int
    user_id: int
    store_name: str
    store_description: Optional[str]
    store_address: Optional[str]
    owner_name: str
    owner_phone: Optional[str]
    owner_email: str
    status: str
    rejection_reason: Optional[str]
    created_at: str
    reviewed_at: Optional[str]

    class Config:
        from_attributes = True


class DeliveryRequestCreateSchema(BaseModel):
    """مخطط إنشاء طلب توصيل"""
    vehicle_type: str = Field(..., description="نوع المركبة")
    vehicle_model: Optional[str] = Field(None, description="موديل المركبة")
    vehicle_color: Optional[str] = Field(None, description="لون المركبة")
    vehicle_plate: Optional[str] = Field(None, description="لوحة المركبة")
    license_number: str = Field(..., description="رقم الرخصة")
    full_name: str = Field(..., description="الاسم الكامل")
    phone: str = Field(..., description="رقم الهاتف")
    email: str = Field(..., description="البريد الإلكتروني")
    experience_years: Optional[int] = Field(None, description="سنوات الخبرة")
    working_hours: Optional[str] = Field(None, description="ساعات العمل")
    service_areas: Optional[str] = Field(None, description="مناطق الخدمة")


class DeliveryRequestResponseSchema(BaseModel):
    """مخطط استجابة طلب توصيل"""
    id: int
    user_id: int
    vehicle_type: str
    vehicle_model: Optional[str]
    vehicle_color: Optional[str]
    vehicle_plate: Optional[str]
    license_number: str
    full_name: str
    phone: str
    email: str
    status: str
    rejection_reason: Optional[str]
    experience_years: Optional[int]
    working_hours: Optional[str]
    service_areas: Optional[str]
    created_at: str
    reviewed_at: Optional[str]

    class Config:
        from_attributes = True


class RejectRequestSchema(BaseModel):
    """مخطط رفض طلب"""
    reason: str = Field(..., description="سبب الرفض")


class RequestStatsSchema(BaseModel):
    """مخطط إحصائيات الطلبات"""
    merchants: dict
    delivery: dict
    total_pending: int
    total_approved: int
    total_rejected: int


# ==================== المسارات ====================

router = APIRouter(prefix="/requests", tags=["إدارة الطلبات"])


# ==================== مسارات التجار ====================

@router.post(
    "/store/create",
    response_model=StoreRequestResponseSchema,
    status_code=201,
    summary="إنشاء طلب متجر جديد"
)
def create_store_request(
    request_data: StoreRequestCreateSchema,
    user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_database_session)
):
    """إنشاء طلب جديد لإنشاء متجر"""
    service = RequestService(db)

    # تحويل التاريخ إلى نص
    result = service.create_store_request(
        user_id=user_id,
        store_name=request_data.store_name,
        store_description=request_data.store_description,
        store_address=request_data.store_address,
        owner_name=request_data.owner_name,
        owner_phone=request_data.owner_phone,
        owner_email=request_data.owner_email
    )

    return StoreRequestResponseSchema(
        id=result.id,
        user_id=result.user_id,
        store_name=result.store_name,
        store_description=result.store_description,
        store_address=result.store_address,
        owner_name=result.owner_name,
        owner_phone=result.owner_phone,
        owner_email=result.owner_email,
        status=result.status,
        rejection_reason=result.rejection_reason,
        created_at=result.created_at.isoformat() if result.created_at else None,
        reviewed_at=result.reviewed_at.isoformat() if result.reviewed_at else None
    )


@router.get(
    "/store/my",
    response_model=Optional[StoreRequestResponseSchema],
    summary="طلب متجر المستخدم الحالي"
)
def get_my_store_request(
    user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_database_session)
):
    """الحصول على طلب المتجر للمستخدم الحالي"""
    service = RequestService(db)
    result = service.get_store_request_by_user(user_id)

    if not result:
        return None

    return StoreRequestResponseSchema(
        id=result.id,
        user_id=result.user_id,
        store_name=result.store_name,
        store_description=result.store_description,
        store_address=result.store_address,
        owner_name=result.owner_name,
        owner_phone=result.owner_phone,
        owner_email=result.owner_email,
        status=result.status,
        rejection_reason=result.rejection_reason,
        created_at=result.created_at.isoformat() if result.created_at else None,
        reviewed_at=result.reviewed_at.isoformat() if result.reviewed_at else None
    )


@router.get(
    "/store/all",
    response_model=List[StoreRequestResponseSchema],
    summary="جميع طلبات المتاجر"
)
def get_all_store_requests(
    status_filter: Optional[str] = Query(None, description="فلترة حسب الحالة"),
    admin_role: str = Depends(require_admin_role),
    db: Session = Depends(get_database_session)
):
    """الحصول على جميع طلبات المتاجر (للمسؤول فقط)"""
    service = RequestService(db)
    results = service.get_store_requests(status_filter)

    return [
        StoreRequestResponseSchema(
            id=r.id,
            user_id=r.user_id,
            store_name=r.store_name,
            store_description=r.store_description,
            store_address=r.store_address,
            owner_name=r.owner_name,
            owner_phone=r.owner_phone,
            owner_email=r.owner_email,
            status=r.status,
            rejection_reason=r.rejection_reason,
            created_at=r.created_at.isoformat() if r.created_at else None,
            reviewed_at=r.reviewed_at.isoformat() if r.reviewed_at else None
        )
        for r in results
    ]


@router.put(
    "/store/{request_id}/approve",
    response_model=StoreRequestResponseSchema,
    summary="الموافقة على طلب متجر"
)
def approve_store_request(
    request_id: int,
    admin_id: int = Depends(require_admin_role),
    db: Session = Depends(get_database_session)
):
    """الموافقة على طلب متجر (للمسؤول فقط)"""
    service = RequestService(db)
    result = service.approve_store_request(request_id, admin_id)

    return StoreRequestResponseSchema(
        id=result.id,
        user_id=result.user_id,
        store_name=result.store_name,
        store_description=result.store_description,
        store_address=result.store_address,
        owner_name=result.owner_name,
        owner_phone=result.owner_phone,
        owner_email=result.owner_email,
        status=result.status,
        rejection_reason=result.rejection_reason,
        created_at=result.created_at.isoformat() if result.created_at else None,
        reviewed_at=result.reviewed_at.isoformat() if result.reviewed_at else None
    )


@router.put(
    "/store/{request_id}/reject",
    response_model=StoreRequestResponseSchema,
    summary="رفض طلب متجر"
)
def reject_store_request(
    request_id: int,
    reject_data: RejectRequestSchema,
    admin_id: str = Depends(require_admin_role),
    db: Session = Depends(get_database_session)
):
    """رفض طلب متجر (للمسؤول فقط)"""
    service = RequestService(db)
    result = service.reject_store_request(
        request_id,
        int(admin_id.split('_')[-1]) if isinstance(admin_id, str) else admin_id,
        reject_data.reason
    )

    return StoreRequestResponseSchema(
        id=result.id,
        user_id=result.user_id,
        store_name=result.store_name,
        store_description=result.store_description,
        store_address=result.store_address,
        owner_name=result.owner_name,
        owner_phone=result.owner_phone,
        owner_email=result.owner_email,
        status=result.status,
        rejection_reason=result.rejection_reason,
        created_at=result.created_at.isoformat() if result.created_at else None,
        reviewed_at=result.reviewed_at.isoformat() if result.reviewed_at else None
    )


# ==================== مسارات التوصيل ====================

@router.post(
    "/delivery/create",
    response_model=DeliveryRequestResponseSchema,
    status_code=201,
    summary="إنشاء طلب توصيل جديد"
)
def create_delivery_request(
    request_data: DeliveryRequestCreateSchema,
    user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_database_session)
):
    """إنشاء طلب جديد للانضمام كمندوب توصيل"""
    service = RequestService(db)

    result = service.create_delivery_request(
        user_id=user_id,
        vehicle_type=request_data.vehicle_type,
        vehicle_model=request_data.vehicle_model,
        vehicle_color=request_data.vehicle_color,
        vehicle_plate=request_data.vehicle_plate,
        license_number=request_data.license_number,
        full_name=request_data.full_name,
        phone=request_data.phone,
        email=request_data.email,
        experience_years=request_data.experience_years,
        working_hours=request_data.working_hours,
        service_areas=request_data.service_areas
    )

    return DeliveryRequestResponseSchema(
        id=result.id,
        user_id=result.user_id,
        vehicle_type=result.vehicle_type,
        vehicle_model=result.vehicle_model,
        vehicle_color=result.vehicle_color,
        vehicle_plate=result.vehicle_plate,
        license_number=result.license_number,
        full_name=result.full_name,
        phone=result.phone,
        email=result.email,
        status=result.status,
        rejection_reason=result.rejection_reason,
        experience_years=result.experience_years,
        working_hours=result.working_hours,
        service_areas=result.service_areas,
        created_at=result.created_at.isoformat() if result.created_at else None,
        reviewed_at=result.reviewed_at.isoformat() if result.reviewed_at else None
    )


@router.get(
    "/delivery/my",
    response_model=Optional[DeliveryRequestResponseSchema],
    summary="طلب التوصيل للمستخدم الحالي"
)
def get_my_delivery_request(
    user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_database_session)
):
    """الحصول على طلب التوصيل للمستخدم الحالي"""
    service = RequestService(db)
    result = service.get_delivery_request_by_user(user_id)

    if not result:
        return None

    return DeliveryRequestResponseSchema(
        id=result.id,
        user_id=result.user_id,
        vehicle_type=result.vehicle_type,
        vehicle_model=result.vehicle_model,
        vehicle_color=result.vehicle_color,
        vehicle_plate=result.vehicle_plate,
        license_number=result.license_number,
        full_name=result.full_name,
        phone=result.phone,
        email=result.email,
        status=result.status,
        rejection_reason=result.rejection_reason,
        experience_years=result.experience_years,
        working_hours=result.working_hours,
        service_areas=result.service_areas,
        created_at=result.created_at.isoformat() if result.created_at else None,
        reviewed_at=result.reviewed_at.isoformat() if result.reviewed_at else None
    )


@router.get(
    "/delivery/all",
    response_model=List[DeliveryRequestResponseSchema],
    summary="جميع طلبات التوصيل"
)
def get_all_delivery_requests(
    status_filter: Optional[str] = Query(None, description="فلترة حسب الحالة"),
    admin_role: str = Depends(require_admin_role),
    db: Session = Depends(get_database_session)
):
    """الحصول على جميع طلبات التوصيل (للمسؤول فقط)"""
    service = RequestService(db)
    results = service.get_delivery_requests(status_filter)

    return [
        DeliveryRequestResponseSchema(
            id=r.id,
            user_id=r.user_id,
            vehicle_type=r.vehicle_type,
            vehicle_model=r.vehicle_model,
            vehicle_color=r.vehicle_color,
            vehicle_plate=r.vehicle_plate,
            license_number=r.license_number,
            full_name=r.full_name,
            phone=r.phone,
            email=r.email,
            status=r.status,
            rejection_reason=r.rejection_reason,
            experience_years=r.experience_years,
            working_hours=r.working_hours,
            service_areas=r.service_areas,
            created_at=r.created_at.isoformat() if r.created_at else None,
            reviewed_at=r.reviewed_at.isoformat() if r.reviewed_at else None
        )
        for r in results
    ]


@router.put(
    "/delivery/{request_id}/approve",
    response_model=DeliveryRequestResponseSchema,
    summary="الموافقة على طلب توصيل"
)
def approve_delivery_request(
    request_id: int,
    admin_id: str = Depends(require_admin_role),
    db: Session = Depends(get_database_session)
):
    """الموافقة على طلب توصيل (للمسؤول فقط)"""
    service = RequestService(db)
    result = service.approve_delivery_request(
        request_id,
        int(admin_id.split('_')[-1]) if isinstance(admin_id, str) else admin_id
    )

    return DeliveryRequestResponseSchema(
        id=result.id,
        user_id=result.user_id,
        vehicle_type=result.vehicle_type,
        vehicle_model=result.vehicle_model,
        vehicle_color=result.vehicle_color,
        vehicle_plate=result.vehicle_plate,
        license_number=result.license_number,
        full_name=result.full_name,
        phone=result.phone,
        email=result.email,
        status=result.status,
        rejection_reason=result.rejection_reason,
        experience_years=result.experience_years,
        working_hours=result.working_hours,
        service_areas=result.service_areas,
        created_at=result.created_at.isoformat() if result.created_at else None,
        reviewed_at=result.reviewed_at.isoformat() if result.reviewed_at else None
    )


@router.put(
    "/delivery/{request_id}/reject",
    response_model=DeliveryRequestResponseSchema,
    summary="رفض طلب توصيل"
)
def reject_delivery_request(
    request_id: int,
    reject_data: RejectRequestSchema,
    admin_id: str = Depends(require_admin_role),
    db: Session = Depends(get_database_session)
):
    """رفض طلب توصيل (للمسؤول فقط)"""
    service = RequestService(db)
    result = service.reject_delivery_request(
        request_id,
        int(admin_id.split('_')[-1]) if isinstance(admin_id, str) else admin_id,
        reject_data.reason
    )

    return DeliveryRequestResponseSchema(
        id=result.id,
        user_id=result.user_id,
        vehicle_type=result.vehicle_type,
        vehicle_model=result.vehicle_model,
        vehicle_color=result.vehicle_color,
        vehicle_plate=result.vehicle_plate,
        license_number=result.license_number,
        full_name=result.full_name,
        phone=result.phone,
        email=result.email,
        status=result.status,
        rejection_reason=result.rejection_reason,
        experience_years=result.experience_years,
        working_hours=result.working_hours,
        service_areas=result.service_areas,
        created_at=result.created_at.isoformat() if result.created_at else None,
        reviewed_at=result.reviewed_at.isoformat() if result.reviewed_at else None
    )


# ==================== إحصائيات الطلبات ====================

@router.get(
    "/stats",
    response_model=RequestStatsSchema,
    summary="إحصائيات الطلبات"
)
def get_request_stats(
    admin_role: str = Depends(require_admin_role),
    db: Session = Depends(get_database_session)
):
    """الحصول على إحصائيات الطلبات (للمسؤول فقط)"""
    service = RequestService(db)
    return service.get_request_stats()
