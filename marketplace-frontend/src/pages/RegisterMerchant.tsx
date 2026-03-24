import React, { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { toast } from 'react-toastify';
import { authService } from '../services/api';
import { Eye, EyeOff, User, Mail, Lock, Phone, MapPin, Store, FileText } from 'lucide-react';

const RegisterMerchant: React.FC = () => {
  const [formData, setFormData] = useState({
    name: '',
    email: '',
    password: '',
    confirmPassword: '',
    phone: '',
    address: '',
    store_name: '',
    store_description: '',
    store_address: '',
  });
  const [showPassword, setShowPassword] = useState(false);
  const [isLoading, setIsLoading] = useState(false);
  const navigate = useNavigate();

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement>) => {
    setFormData({ ...formData, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();

    if (formData.password !== formData.confirmPassword) {
      toast.error('كلمات المرور غير متطابقة');
      return;
    }

    if (formData.password.length < 6) {
      toast.error('كلمة المرور يجب أن تكون 6 أحرف على الأقل');
      return;
    }

    if (!formData.store_name) {
      toast.error('يرجى إدخال اسم المتجر');
      return;
    }

    setIsLoading(true);

    try {
      await authService.register({
        name: formData.name,
        email: formData.email,
        password: formData.password,
        role: 'merchant',
        phone: formData.phone,
        address: formData.address,
        store_name: formData.store_name,
        store_description: formData.store_description,
        store_address: formData.store_address,
      });

      toast.success('تم إرسال طلب التسجيل بنجاح! بانتظار موافقة الإدارة');
      navigate('/login');
    } catch (error: any) {
      const message = error.response?.data?.detail || 'حدث خطأ أثناء التسجيل';
      toast.error(message);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center relative overflow-hidden bg-gradient-to-br from-gray-900 via-purple-900 to-gray-900 py-10">
      <div className="absolute top-0 left-0 w-96 h-96 bg-purple-600/20 rounded-full blur-3xl -translate-x-1/2 -translate-y-1/2" />
      <div className="absolute bottom-0 right-0 w-96 h-96 bg-blue-600/20 rounded-full blur-3xl translate-x-1/2 translate-y-1/2" />

      <div className="relative z-10 w-full max-w-lg px-6">
        <div className="glass rounded-3xl p-8 shadow-2xl">
          <div className="text-center mb-8">
            <div className="inline-flex items-center justify-center w-16 h-16 bg-gradient-to-br from-blue-500 to-purple-500 rounded-full mb-4">
              <Store className="w-8 h-8 text-white" />
            </div>
            <h1 className="text-3xl font-bold text-white mb-2">سوق</h1>
            <p className="text-white/70">إنشاء حساب جديد - تاجر</p>
            <p className="text-amber-400 text-sm mt-2">حسابك سيكون في انتظار موافقة الإدارة</p>
          </div>

          <form onSubmit={handleSubmit} className="space-y-4">
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              <div className="relative">
                <div className="absolute right-4 top-1/2 -translate-y-1/2 text-white/50">
                  <User size={20} />
                </div>
                <input
                  type="text"
                  name="name"
                  value={formData.name}
                  onChange={handleChange}
                  placeholder="الاسم الكامل"
                  className="input-field pr-12"
                  required
                />
              </div>

              <div className="relative">
                <div className="absolute right-4 top-1/2 -translate-y-1/2 text-white/50">
                  <Phone size={20} />
                </div>
                <input
                  type="tel"
                  name="phone"
                  value={formData.phone}
                  onChange={handleChange}
                  placeholder="رقم الهاتف"
                  className="input-field pr-12"
                  dir="ltr"
                />
              </div>
            </div>

            <div className="relative">
              <div className="absolute right-4 top-1/2 -translate-y-1/2 text-white/50">
                <Mail size={20} />
              </div>
              <input
                type="email"
                name="email"
                value={formData.email}
                onChange={handleChange}
                placeholder="البريد الإلكتروني"
                className="input-field pr-12"
                required
                dir="ltr"
              />
            </div>

            <div className="relative">
              <div className="absolute right-4 top-1/2 -translate-y-1/2 text-white/50">
                <Store size={20} />
              </div>
              <input
                type="text"
                name="store_name"
                value={formData.store_name}
                onChange={handleChange}
                placeholder="اسم المتجر"
                className="input-field pr-12"
                required
              />
            </div>

            <div className="relative">
              <div className="absolute right-4 top-3 text-white/50">
                <FileText size={20} />
              </div>
              <textarea
                name="store_description"
                value={formData.store_description}
                onChange={handleChange}
                placeholder="وصف المتجر"
                className="input-field pr-12 min-h-[80px]"
                rows={3}
              />
            </div>

            <div className="relative">
              <div className="absolute right-4 top-1/2 -translate-y-1/2 text-white/50">
                <MapPin size={20} />
              </div>
              <input
                type="text"
                name="store_address"
                value={formData.store_address}
                onChange={handleChange}
                placeholder="عنوان المتجر"
                className="input-field pr-12"
              />
            </div>

            <div className="relative">
              <div className="absolute right-4 top-1/2 -translate-y-1/2 text-white/50">
                <MapPin size={20} />
              </div>
              <input
                type="text"
                name="address"
                value={formData.address}
                onChange={handleChange}
                placeholder="عنوان السكن"
                className="input-field pr-12"
              />
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              <div className="relative">
                <div className="absolute right-4 top-1/2 -translate-y-1/2 text-white/50">
                  <Lock size={20} />
                </div>
                <input
                  type={showPassword ? 'text' : 'password'}
                  name="password"
                  value={formData.password}
                  onChange={handleChange}
                  placeholder="كلمة المرور"
                  className="input-field pr-12"
                  required
                />
              </div>

              <div className="relative">
                <div className="absolute right-4 top-1/2 -translate-y-1/2 text-white/50">
                  <Lock size={20} />
                </div>
                <input
                  type={showPassword ? 'text' : 'password'}
                  name="confirmPassword"
                  value={formData.confirmPassword}
                  onChange={handleChange}
                  placeholder="تأكيد كلمة المرور"
                  className="input-field pr-12"
                  required
                />
              </div>
            </div>

            <button
              type="button"
              onClick={() => setShowPassword(!showPassword)}
              className="text-white/50 text-sm hover:text-white transition-colors"
            >
              {showPassword ? 'إخفاء كلمة المرور' : 'إظهار كلمة المرور'}
            </button>

            <button
              type="submit"
              disabled={isLoading}
              className="btn-primary flex items-center justify-center gap-2 mt-6"
            >
              {isLoading ? (
                <>
                  <div className="w-5 h-5 border-2 border-white/30 border-t-white rounded-full animate-spin" />
                  <span>جاري التسجيل...</span>
                </>
              ) : (
                <span>إنشاء حساب التاجر</span>
              )}
            </button>
          </form>

          <div className="mt-6 text-center">
            <p className="text-white/70">
              لديك حساب بالفعل؟{' '}
              <Link to="/login" className="text-blue-400 hover:text-blue-300 transition-colors font-medium">
                سجل دخول
              </Link>
            </p>
          </div>

          <div className="mt-4 pt-4 border-t border-white/10">
            <div className="flex justify-center gap-3">
              <Link to="/register" className="btn-secondary text-sm">
                عميل
              </Link>
              <Link to="/register/delivery" className="btn-secondary text-sm">
                مندوب توصيل
              </Link>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default RegisterMerchant;
