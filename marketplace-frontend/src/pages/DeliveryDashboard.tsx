import React from 'react';
import { useAuth } from '../context/AuthContext';
import { Truck, Mail, Phone, MapPin, LogOut } from 'lucide-react';

const DeliveryDashboard: React.FC = () => {
  const { user, logout } = useAuth();

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-900 via-purple-900 to-gray-900">
      {/* Header */}
      <header className="glass sticky top-0 z-50">
        <div className="max-w-7xl mx-auto px-6 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-4">
              <div className="w-12 h-12 bg-gradient-to-br from-green-500 to-teal-500 rounded-xl flex items-center justify-center">
                <Truck className="w-6 h-6 text-white" />
              </div>
              <h1 className="text-2xl font-bold text-white">سوق - لوحة مندوب التوصيل</h1>
            </div>
            <div className="flex items-center gap-4">
              <span className="text-white/70">مرحباً، {user?.name}</span>
              <button
                onClick={logout}
                className="btn-secondary flex items-center gap-2"
              >
                <LogOut className="w-4 h-4" />
                تسجيل الخروج
              </button>
            </div>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto px-6 py-8">
        {/* Welcome Section */}
        <div className="glass rounded-3xl p-8 mb-8">
          <h2 className="text-3xl font-bold text-white mb-4">
            مرحباً بك في لوحة مندوب التوصيل! 🚚
          </h2>
          <p className="text-white/70 text-lg">
            {user?.status === 'approved'
              ? 'أهلاً بك! يمكنك الآن استلام طلبات التوصيل وتوصيلها.'
              : 'حسابك قيد المراجعة من قبل الإدارة. سنخبرك عند الموافقة.'}
          </p>
        </div>

        {/* Delivery Info Card */}
        <div className="glass rounded-3xl p-8 mb-8">
          <h3 className="text-xl font-bold text-white mb-6 flex items-center gap-2">
            <Truck className="w-5 h-5" />
            معلومات التوصيل
          </h3>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div className="flex items-center gap-4 p-4 bg-white/5 rounded-xl">
              <div className="w-12 h-12 bg-blue-500/20 rounded-xl flex items-center justify-center">
                <Truck className="w-6 h-6 text-blue-400" />
              </div>
              <div>
                <p className="text-white/50 text-sm">نوع المركبة</p>
                <p className="text-white font-medium">{user?.vehicle_type || 'غير محدد'}</p>
              </div>
            </div>

            <div className="flex items-center gap-4 p-4 bg-white/5 rounded-xl">
              <div className="w-12 h-12 bg-purple-500/20 rounded-xl flex items-center justify-center">
                <Truck className="w-6 h-6 text-purple-400" />
              </div>
              <div>
                <p className="text-white/50 text-sm">رقم الرخصة</p>
                <p className="text-white font-medium">{user?.license_number || 'غير محدد'}</p>
              </div>
            </div>

            <div className="flex items-center gap-4 p-4 bg-white/5 rounded-xl">
              <div className="w-12 h-12 bg-green-500/20 rounded-xl flex items-center justify-center">
                <Phone className="w-6 h-6 text-green-400" />
              </div>
              <div>
                <p className="text-white/50 text-sm">رقم الهاتف</p>
                <p className="text-white font-medium">{user?.phone || 'غير محدد'}</p>
              </div>
            </div>

            <div className="flex items-center gap-4 p-4 bg-white/5 rounded-xl">
              <div className="w-12 h-12 bg-orange-500/20 rounded-xl flex items-center justify-center">
                <MapPin className="w-6 h-6 text-orange-400" />
              </div>
              <div>
                <p className="text-white/50 text-sm">المنطقة</p>
                <p className="text-white font-medium">{user?.address || 'غير محدد'}</p>
              </div>
            </div>
          </div>

          {/* Status Badge */}
          <div className="mt-6 p-4 bg-white/5 rounded-xl">
            <div className="flex items-center justify-between">
              <span className="text-white/50">حالة الحساب:</span>
              <span className={`px-4 py-2 rounded-full text-sm font-medium ${
                user?.status === 'approved'
                  ? 'bg-green-500/20 text-green-400'
                  : user?.status === 'pending'
                  ? 'bg-yellow-500/20 text-yellow-400'
                  : 'bg-red-500/20 text-red-400'
              }`}>
                {user?.status === 'approved' ? 'مفعل - يمكنك استلام الطلبات' :
                 user?.status === 'pending' ? 'قيد المراجعة' : 'مرفوض'}
              </span>
            </div>
          </div>
        </div>

        {/* Coming Soon Section */}
        {user?.status === 'approved' && (
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            <div className="glass rounded-2xl p-6 text-center opacity-60">
              <div className="w-16 h-16 bg-white/10 rounded-full flex items-center justify-center mx-auto mb-4">
                <Truck className="w-8 h-8 text-white" />
              </div>
              <h4 className="text-white font-bold mb-2">الطلبات المتاحة</h4>
              <p className="text-white/50 text-sm">قريباً</p>
            </div>

            <div className="glass rounded-2xl p-6 text-center opacity-60">
              <div className="w-16 h-16 bg-white/10 rounded-full flex items-center justify-center mx-auto mb-4">
                <Truck className="w-8 h-8 text-white" />
              </div>
              <h4 className="text-white font-bold mb-2">الطلبات الحالية</h4>
              <p className="text-white/50 text-sm">قريباً</p>
            </div>

            <div className="glass rounded-2xl p-6 text-center opacity-60">
              <div className="w-16 h-16 bg-white/10 rounded-full flex items-center justify-center mx-auto mb-4">
                <Truck className="w-8 h-8 text-white" />
              </div>
              <h4 className="text-white font-bold mb-2">سجل التوصيلات</h4>
              <p className="text-white/50 text-sm">قريباً</p>
            </div>
          </div>
        )}
      </main>
    </div>
  );
};

export default DeliveryDashboard;
