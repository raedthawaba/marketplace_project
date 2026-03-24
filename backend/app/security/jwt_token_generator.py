"""
مولد رموز JWT
JWT Token Generator
"""
from datetime import datetime, timedelta, timezone
from typing import Optional, Dict, Any
from jose import JWTError, jwt

from app.config.app_config_settings import settings


class JWTTokenGenerator:
    """
    معالجة عمليات JWT
    """

    def __init__(self):
        self.secret_key = settings.JWT_SECRET_KEY
        self.algorithm = settings.JWT_ALGORITHM
        self.expire_minutes = settings.JWT_ACCESS_TOKEN_EXPIRE_MINUTES

    def create_access_token(
        self,
        user_id: int,
        role: str,
        expires_delta: Optional[timedelta] = None
    ) -> str:
        """إنشاء رمز وصول جديد"""
        if expires_delta:
            expire = datetime.now(timezone.utc) + expires_delta
        else:
            expire = datetime.now(timezone.utc) + timedelta(minutes=self.expire_minutes)

        payload = {
            "sub": str(user_id),
            "role": role,
            "exp": expire,
            "iat": datetime.now(timezone.utc),
            "type": "access"
        }

        encoded_jwt = jwt.encode(payload, self.secret_key, algorithm=self.algorithm)
        return encoded_jwt

    def verify_token(self, token: str) -> Optional[Dict[str, Any]]:
        """التحقق من الرمز"""
        try:
            payload = jwt.decode(
                token,
                self.secret_key,
                algorithms=[self.algorithm]
            )
            return payload
        except JWTError:
            return None

    def get_user_id_from_token(self, token: str) -> Optional[int]:
        """استخراج معرف المستخدم من الرمز"""
        payload = self.verify_token(token)
        if payload and "sub" in payload:
            try:
                return int(payload["sub"])
            except (ValueError, TypeError):
                return None
        return None

    def get_role_from_token(self, token: str) -> Optional[str]:
        """استخراج دور المستخدم من الرمز"""
        payload = self.verify_token(token)
        if payload and "role" in payload:
            return payload["role"]
        return None


# إنشاء نسخة واحدة
jwt_generator = JWTTokenGenerator()
