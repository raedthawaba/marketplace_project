import React, { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { toast } from 'react-toastify';
import { useAuth } from '../context/AuthContext';
import { requestService } from '../services/api';
import { Store, Mail, Phone, MapPin, FileText, User, ArrowRight, Loader } from 'lucide-react';

const MerchantRequest: React.FC = () => {
  const { user } = useAuth();
  const navigate = useNavigate();
  const [isLoading, setIsLoading] = useState(false);
  const [formData, setFormData] = useState({
    store_name: '',
    store_description: '',
    store_address: '',
    owner_name: user?.name || '',
    owner_phone: user?.phone || '',
    owner_email: user?.email || '',
  });

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement>) => {
    setFormData({ ...formData, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();

    if (!formData.store_name) {
      toast.error('يرجى إدخال اسم المتجر');
      return;
    }

    if (!formData.store_description) {
      toast.error('يرجى إدخال وصف المتجر');
      return;
    }

    if (!formData.store_address) {
      toast.error('يرجى إدخال عنوان المتجر');
      return;
    }

    setIsLoading(true);

    try {
      await requestService.createStoreRequest(formData);
      toast.success('تم إرسال طلب إنشاء المتجر بنجاح! بانتظار موافقة الإدارة');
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
          <div className="inline-flex items-center justify-center w-20 h-20 bg-gradient-to-br from-purple-500 to-pink-500 rounded-full mb-6">
            <Store className="w-10 h-10 text-white" />
          </div>
          <h1 className="text-4xl font-bold text-white mb-4">إنشاء متجر جديد</h1>
          <p className="text-white/70 text-lg max-w-2xl mx-auto">
            املأ البيانات التالية لطلب إنشاء متجرك الخاص. سيتم مراجعة طلبك من قبل الإدارة.
          </p>
        </div>

        {/* Form Card */}
        <div className="glass rounded-3xl p-8">
          <form onSubmit={handleSubmit} className="space-y-6">
            {/* Store Name */}
            <div className="space-y-2">
              <label className="text-white/80 text-sm font-medium flex items-center gap-2">
                <Store className="w-4 h-4" />
                اسم المتجر *
              </label>
              <input
                type="text"
                name="store_name"
                value={formData.store_name}
                onChange={handleChange}
                placeholder="مثال: متجر الأحذية الذهبية"
                className="input-field"
                required
              />
            </div>

            {/* Store Description */}
            <div className="space-y-2">
              <label className="text-white/80 text-sm font-medium flex items-center gap-2">
                <FileText className="w-4 h-4" />
                وصف المتجر *
              </label>
              <textarea
                name="store_description"
                value={formData.store_description}
                onChange={handleChange}
                placeholder="اكتب وصفاً مختصراً عن متجرك ومنتجاتك..."
                className="input-field min-h-[120px]"
                required
              />
            </div>

            {/* Store Address */}
            <div className="space-y-2">
              <label className="text-white/80 text-sm font-medium flex items-center gap-2">
                <MapPin className="w-4 h-4" />
                عنوان المتجر *
              </label>
              <input
                type="text"
                name="store_address"
                value={formData.store_address}
                onChange={handleChange}
                placeholder="المدينة، الحي، الشارع..."
                className="input-field"
                required
              />
            </div>

            {/* Divider */}
            <div className="border-t border-white/10 pt-6">
              <h3 className="text-lg font-bold text-white mb-4">معلومات صاحب المتجر</h3>

              <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                {/* Owner Name */}
                <div className="space-y-2">
                  <label className="text-white/80 text-sm font-medium flex items-center gap-2">
                    <User className="w-4 h-4" />
                    الاسم *
                  </label>
                  <input
                    type="text"
                    name="owner_name"
                    value={formData.owner_name}
                    onChange={handleChange}
                    placeholder="اسمك الكامل"
                    className="input-field"
                    required
                  />
                </div>

                {/* Owner Phone */}
                <div className="space-y-2">
                  <label className="text-white/80 text-sm font-medium flex items-center gap-2">
                    <Phone className="w-4 h-4" />
                    رقم الهاتف
                  </label>
                  <input
                    type="tel"
                    name="owner_phone"
                    value={formData.owner_phone}
                    onChange={handleChange}
                    placeholder="+966501234567"
                    className="input-field"
                    dir="ltr"
                  />
                </div>
              </div>

              {/* Owner Email */}
              <div className="space-y-2 mt-6">
                <label className="text-white/80 text-sm font-medium flex items-center gap-2">
                  <Mail className="w-4 h-4" />
                  البريد الإلكتروني *
                </label>
                <input
                  type="email"
                  name="owner_email"
                  value={formData.owner_email}
                  onChange={handleChange}
                  placeholder="your@email.com"
                  className="input-field"
                  dir="ltr"
                  required
                />
              </div>
            </div>

            {/* Info Box */}
            <div className="bg-amber-500/10 border border-amber-500/30 rounded-xl p-4">
              <p className="text-amber-400 text-sm flex items-start gap-2">
                <span className="text-xl">ℹ️</span>
                <span>
                  سيتم مراجعة طلبك من قبل الإدارة خلال 24-48 ساعة. ستتلقى إشعاراً عند اتخاذ القرار.
                  لا يمكنك إضافة منتجات حتى يتم الموافقة على طلبك.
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

export default MerchantRequest;
