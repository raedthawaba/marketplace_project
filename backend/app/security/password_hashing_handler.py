"""
معالج تشفير كلمات المرور
Password Hashing Handler
"""
from passlib.context import CryptContext

# إنشاء سياق كلمة المرور مع bcrypt
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


class PasswordHashingHandler:
    """
    معالجة تشفير والتحقق من كلمات المرور
    """

    @staticmethod
    def hash_password(plain_password: str) -> str:
        """تشفير كلمة المرور"""
        return pwd_context.hash(plain_password)

    @staticmethod
    def verify_password(plain_password: str, hashed_password: str) -> bool:
        """التحقق من كلمة المرور"""
        return pwd_context.verify(plain_password, hashed_password)


# إنشاء نسخة واحدة للاستخدام
password_handler = PasswordHashingHandler()
