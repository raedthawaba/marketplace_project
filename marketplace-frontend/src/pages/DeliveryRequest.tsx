import React, { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { toast } from 'react-toastify';
import { useAuth } from '../context/AuthContext';
import { requestService } from '../services/api';
import { Truck, Mail, Phone, User, CreditCard, Clock, MapPin, ArrowRight, Loader } from 'lucide-react';

const DeliveryRequest: React.FC = () => {
  const { user } = useAuth();
  const navigate = useNavigate();
  const [isLoading, setIsLoading] = useState(false);
  const [formData, setFormData] = useState({
    vehicle_type: '',
    vehicle_model: '',
    vehicle_color: '',
    vehicle_plate: '',
    license_number: '',
    full_name: user?.name || '',
    phone: user?.phone || '',
    email: user?.email || '',
    experience_years: '',
    working_hours: '',
    service_areas: '',
  });

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement | HTMLSelectElement>) => {
    const { name, value } = e.target;
    setFormData({ ...formData, [name]: value });
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();

    if (!formData.vehicle_type) {
      toast.error('يرجى اختيار نوع المركبة');
      return;
    }

    if (!formData.license_number) {
      toast.error('يرجى إدخال رقم الرخصة');
      return;
    }

    if (!formData.full_name) {
      toast.error('يرجى إدخال الاسم الكامل');
      return;
    }

    if (!formData.phone) {
      toast.error('يرجى إدخال رقم الهاتف');
      return;
    }

    setIsLoading(true);

    try {
      const requestData = {
        ...formData,
        experience_years: formData.experience_years ? parseInt(formData.experience_years) : undefined,
      };

      await requestService.createDeliveryRequest(requestData);
      toast.success('تم إرسال طلب الانضمام بنجاح! بانتظار موافقة الإدارة');
      navigate('/dashboard');
    } catch (error: any) {
      const message = error.response?.data?.detail || 'حدث خطأ أثناء إرسال الطلب';
      toast.error(message);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-900 via-purple-900 to-gray-900 py-10">
      <div className="max-w-4xl mx-auto px-6">
        {/* Header */}
        <div className="text-center mb-10">
          <div className="inline-flex items-center justify-center w-20 h-20 bg-gradient-to-br from-green-500 to-teal-500 rounded-full mb-6">
            <Truck className="w-10 h-10 text-white" />
          </div>
          <h1 className="text-4xl font-bold text-white mb-4">الانضمام كمندوب توصيل</h1>
          <p className="text-white/70 text-lg max-w-2xl mx-auto">
            املأ البيانات التالية لطلب الانضمام كمندوب توصيل. سيقوم فريقنا بمراجعة طلبك والتواصل معك.
          </p>
        </div>

        {/* Form Card */}
        <div className="glass rounded-3xl p-8">
          <form onSubmit={handleSubmit} className="space-y-6">
            {/* Vehicle Info */}
            <div className="space-y-2">
              <h3 className="text-lg font-bold text-white mb-4 flex items-center gap-2">
                <Truck className="w-5 h-5 text-green-400" />
                معلومات المركبة
              </h3>

              <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                {/* Vehicle Type */}
                <div className="space-y-2">
                  <label className="text-white/80 text-sm font-medium">
                    نوع المركبة *
                  </label>
                  <select
                    name="vehicle_type"
                    value={formData.vehicle_type}
                    onChange={handleChange}
                    className="input-field"
                    required
                  >
                    <option value="">اختر نوع المركبة</option>
                    <option value="دراجة نارية">دراجة نارية</option>
                    <option value="سيارة">سيارة</option>
                    <option value="شاحنة">شاحنة</option>
                    <option value="باص">باص</option>
                  </select>
                </div>

                {/* Vehicle Model */}
                <div className="space-y-2">
                  <label className="text-white/80 text-sm font-medium">
                    موديل المركبة
                  </label>
                  <input
                    type="text"
                    name="vehicle_model"
                    value={formData.vehicle_model}
                    onChange={handleChange}
                    placeholder="مثال: Toyota Corolla 2023"
                    className="input-field"
                  />
                </div>

                {/* Vehicle Color */}
                <div className="space-y-2">
                  <label className="text-white/80 text-sm font-medium">
                    لون المركبة
                  </label>
                  <input
                    type="text"
                    name="vehicle_color"
                    value={formData.vehicle_color}
                    onChange={handleChange}
                    placeholder="مثال: أبيض"
                    className="input-field"
                  />
                </div>

                {/* Vehicle Plate */}
                <div className="space-y-2">
                  <label className="text-white/80 text-sm font-medium">
                    رقم اللوحة
                  </label>
                  <input
                    type="text"
                    name="vehicle_plate"
                    value={formData.vehicle_plate}
                    onChange={handleChange}
                    placeholder="مثال: 1234 أ ب"
                    className="input-field"
                    dir="ltr"
                  />
                </div>
              </div>

              {/* License Number */}
              <div className="mt-6 space-y-2">
                <label className="text-white/80 text-sm font-medium flex items-center gap-2">
                  <CreditCard className="w-4 h-4" />
                  رقم رخصة القيادة *
                </label>
                <input
                  type="text"
                  name="license_number"
                  value={formData.license_number}
                  onChange={handleChange}
                  placeholder="رقم الرخصة"
                  className="input-field"
                  dir="ltr"
                  required
                />
              </div>
            </div>

            {/* Personal Info */}
            <div className="border-t border-white/10 pt-6 space-y-2">
              <h3 className="text-lg font-bold text-white mb-4 flex items-center gap-2">
                <User className="w-5 h-5 text-blue-400" />
                المعلومات الشخصية
              </h3>

              <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                {/* Full Name */}
                <div className="space-y-2">
                  <label className="text-white/80 text-sm font-medium">
                    الاسم الكامل *
                  </label>
                  <input
                    type="text"
                    name="full_name"
                    value={formData.full_name}
                    onChange={handleChange}
                    placeholder="اسمك الكامل"
                    className="input-field"
                    required
                  />
                </div>

                {/* Phone */}
                <div className="space-y-2">
                  <label className="text-white/80 text-sm font-medium">
                    رقم الهاتف *
                  </label>
                  <input
                    type="tel"
                    name="phone"
                    value={formData.phone}
                    onChange={handleChange}
                    placeholder="+966501234567"
                    className="input-field"
                    dir="ltr"
                    required
                  />
                </div>

                {/* Email */}
                <div className="space-y-2 md:col-span-2">
                  <label className="text-white/80 text-sm font-medium flex items-center gap-2">
                    <Mail className="w-4 h-4" />
                    البريد الإلكتروني
                  </label>
                  <input
                    type="email"
                    name="email"
                    value={formData.email}
                    onChange={handleChange}
                    placeholder="your@email.com"
                    className="input-field"
                    dir="ltr"
                  />
                </div>
              </div>
            </div>

            {/* Additional Info */}
            <div className="border-t border-white/10 pt-6 space-y-2">
              <h3 className="text-lg font-bold text-white mb-4 flex items-center gap-2">
                <Clock className="w-5 h-5 text-purple-400" />
                معلومات إضافية (اختياري)
              </h3>

              <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                {/* Experience */}
                <div className="space-y-2">
                  <label className="text-white/80 text-sm font-medium">
                    سنوات الخبرة في التوصيل
                  </label>
                  <input
                    type="number"
                    name="experience_years"
                    value={formData.experience_years}
                    onChange={handleChange}
                    placeholder="عدد السنوات"
                    className="input-field"
                    min="0"
                    max="50"
                  />
                </div>

                {/* Working Hours */}
                <div className="space-y-2">
                  <label className="text-white/80 text-sm font-medium">
                    ساعات العمل المفضلة
                  </label>
                  <input
                    type="text"
                    name="working_hours"
                    value={formData.working_hours}
                    onChange={handleChange}
                    placeholder="مثال: 8 صباحاً - 10 مساءً"
                    className="input-field"
                  />
                </div>

                {/* Service Areas */}
                <div className="space-y-2 md:col-span-2">
                  <label className="text-white/80 text-sm font-medium flex items-center gap-2">
                    <MapPin className="w-4 h-4" />
                    المناطق التي تخدمها
                  </label>
                  <textarea
                    name="service_areas"
                    value={formData.service_areas}
                    onChange={handleChange}
                    placeholder="اذكر المناطق التي يمكنك التوصيل إليها..."
                    className="input-field min-h-[80px]"
                  />
                </div>
              </div>
            </div>

            {/* Info Box */}
            <div className="bg-amber-500/10 border border-amber-500/30 rounded-xl p-4">
              <p className="text-amber-400 text-sm flex items-start gap-2">
                <span className="text-xl">ℹ️</span>
                <span>
                  سيتم مراجعة طلبك من قبل الإدارة. سنخبرك عند الموافقة حتى تبدأ عملك كمندوب توصيل.
                </span>
              </p>
            </div>

            {/* Actions */}
            <div className="flex gap-4 pt-4">
              <button
                type="submit"
                disabled={isLoading}
                className="btn-primary flex items-center justify-center gap-2 flex-1"
              >
                {isLoading ? (
                  <>
                    <Loader className="w-5 h-5 animate-spin" />
                    <span>جاري الإرسال...</span>
                  </>
                ) : (
                  <>
                    <span>إرسال الطلب</span>
                    <ArrowRight className="w-5 h-5" />
                  </>
                )}
              </button>
              <Link
                to="/dashboard"
                className="btn-secondary px-8"
              >
                إلغاء
              </Link>
            </div>
          </form>
        </div>

        {/* Back Link */}
        <div className="text-center mt-8">
          <Link
            to="/dashboard"
            className="text-white/50 hover:text-white transition-colors"
          >
            ← العودة للوحة التحكم
          </Link>
        </div>
      </div>
    </div>
  );
};

export default DeliveryRequest;
