import React, { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { toast } from 'react-toastify';
import { authService } from '../services/api';
import { Eye, EyeOff, User, Mail, Lock, Phone, MapPin } from 'lucide-react';

const Register: React.FC = () => {
  const [formData, setFormData] = useState({
    name: '',
    email: '',
    password: '',
    confirmPassword: '',
    phone: '',
    address: '',
  });
  const [showPassword, setShowPassword] = useState(false);
  const [isLoading, setIsLoading] = useState(false);
  const navigate = useNavigate();

  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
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

    setIsLoading(true);

    try {
      await authService.register({
        name: formData.name,
        email: formData.email,
        password: formData.password,
        role: 'user',
        phone: formData.phone,
        address: formData.address,
      });

      toast.success('تم إنشاء حسابك بنجاح! يمكنك الآن تسجيل الدخول');
      navigate('/login');
    } catch (error: any) {
      const message = error.response?.data?.detail || 'حدث خطأ أثناء التسجيل';
      toast.error(message);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center relative overflow-hidden bg-gradient-to-br from-gray-900 via-purple-900 to-gray-900">
      {/* Decorative Elements */}
      <div className="absolute top-0 left-0 w-96 h-96 bg-purple-600/20 rounded-full blur-3xl -translate-x-1/2 -translate-y-1/2" />
      <div className="absolute bottom-0 right-0 w-96 h-96 bg-blue-600/20 rounded-full blur-3xl translate-x-1/2 translate-y-1/2" />

      <div className="relative z-10 w-full max-w-md px-6">
        <div className="glass rounded-3xl p-8 shadow-2xl">
          {/* Header */}
          <div className="text-center mb-8">
            <h1 className="text-3xl font-bold text-white mb-2">سوق</h1>
            <p className="text-white/70">إنشاء حساب جديد - عميل</p>
          </div>

          {/* Form */}
          <form onSubmit={handleSubmit} className="space-y-4">
            {/* Name Field */}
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

            {/* Email Field */}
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

            {/* Phone Field */}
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

            {/* Address Field */}
            <div className="relative">
              <div className="absolute right-4 top-1/2 -translate-y-1/2 text-white/50">
                <MapPin size={20} />
              </div>
              <input
                type="text"
                name="address"
                value={formData.address}
                onChange={handleChange}
                placeholder="العنوان"
                className="input-field pr-12"
              />
            </div>

            {/* Password Field */}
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
              <button
                type="button"
                onClick={() => setShowPassword(!showPassword)}
                className="absolute left-4 top-1/2 -translate-y-1/2 text-white/50 hover:text-white transition-colors"
              >
                {showPassword ? <EyeOff size={20} /> : <Eye size={20} />}
              </button>
            </div>

            {/* Confirm Password Field */}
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

            {/* Submit Button */}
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
                <span>إنشاء حساب</span>
              )}
            </button>
          </form>

          {/* Login Link */}
          <div className="mt-6 text-center">
            <p className="text-white/70">
              لديك حساب بالفعل؟{' '}
              <Link to="/login" className="text-blue-400 hover:text-blue-300 transition-colors font-medium">
                سجل دخول
              </Link>
            </p>
          </div>

          {/* Registration Options */}
          <div className="mt-6 pt-6 border-t border-white/10">
            <p className="text-center text-white/50 text-sm mb-4">التسجيل كـ:</p>
            <div className="grid grid-cols-2 gap-3">
              <Link
                to="/register"
                className="btn-secondary text-center text-sm bg-blue-500/20"
              >
                عميل
              </Link>
              <Link
                to="/register/merchant"
                className="btn-secondary text-center text-sm"
              >
                تاجر
              </Link>
              <Link
                to="/register/delivery"
                className="col-span-2 btn-secondary text-center text-sm"
              >
                مندوب توصيل
              </Link>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Register;
