import React, { useState, useEffect } from 'react';
import { useAuth } from '../context/AuthContext';
import { adminService, requestService } from '../services/api';
import { toast } from 'react-toastify';
import {
  LayoutDashboard,
  Users,
  Store,
  Truck,
  LogOut,
  Check,
  X,
  Search,
  ChevronRight,
  TrendingUp,
  Clock,
  CheckCircle,
  XCircle,
  Eye,
  AlertCircle,
  RefreshCw,
  Inbox,
  Filter
} from 'lucide-react';

interface RequestStats {
  merchants: {
    pending: number;
    approved: number;
    rejected: number;
    total: number;
  };
  delivery: {
    pending: number;
    approved: number;
    rejected: number;
    total: number;
  };
  total_pending: number;
  total_approved: number;
  total_rejected: number;
}

interface StoreRequest {
  id: number;
  user_id: number;
  store_name: string;
  store_description: string;
  store_address: string;
  owner_name: string;
  owner_phone: string;
  owner_email: string;
  status: string;
  rejection_reason: string;
  created_at: string;
  reviewed_at: string;
}

interface DeliveryRequest {
  id: number;
  user_id: number;
  vehicle_type: string;
  vehicle_model: string;
  license_number: string;
  full_name: string;
  phone: string;
  email: string;
  status: string;
  rejection_reason: string;
  experience_years: number;
  created_at: string;
  reviewed_at: string;
}

interface User {
  id: number;
  name: string;
  email: string;
  role: string;
  status: string;
  is_active: boolean;
  phone?: string;
  created_at: string;
}

const AdminDashboard: React.FC = () => {
  const { user, logout } = useAuth();
  const [activeTab, setActiveTab] = useState('dashboard');
  const [requestStats, setRequestStats] = useState<RequestStats | null>(null);
  const [storeRequests, setStoreRequests] = useState<StoreRequest[]>([]);
  const [deliveryRequests, setDeliveryRequests] = useState<DeliveryRequest[]>([]);
  const [users, setUsers] = useState<User[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [searchTerm, setSearchTerm] = useState('');
  const [statusFilter, setStatusFilter] = useState<string>('');
  const [selectedRequest, setSelectedRequest] = useState<any>(null);
  const [rejectModalOpen, setRejectModalOpen] = useState(false);
  const [rejectReason, setRejectReason] = useState('');

  useEffect(() => {
    fetchData();
  }, [activeTab]);

  const fetchData = async () => {
    setIsLoading(true);
    try {
      if (activeTab === 'dashboard') {
        const statsRes = await requestService.getRequestStats();
        setRequestStats(statsRes.data);
      }

      if (activeTab === 'store-requests') {
        const params = statusFilter ? { status_filter: statusFilter } : {};
        const res = await requestService.getAllStoreRequests(statusFilter || undefined);
        setStoreRequests(res.data);
      }

      if (activeTab === 'delivery-requests') {
        const res = await requestService.getAllDeliveryRequests(statusFilter || undefined);
        setDeliveryRequests(res.data);
      }

      if (activeTab === 'users') {
        const res = await adminService.getUsers();
        setUsers(res.data);
      }
    } catch (error) {
      toast.error('حدث خطأ أثناء تحميل البيانات');
    } finally {
      setIsLoading(false);
    }
  };

  const handleApproveStore = async (requestId: number) => {
    try {
      await requestService.approveStoreRequest(requestId);
      toast.success('تمت الموافقة على الطلب بنجاح');
      fetchData();
      setSelectedRequest(null);
    } catch (error) {
      toast.error('حدث خطأ أثناء الموافقة');
    }
  };

  const handleRejectStore = async () => {
    if (!selectedRequest || !rejectReason) {
      toast.error('يرجى إدخال سبب الرفض');
      return;
    }

    try {
      await requestService.rejectStoreRequest(selectedRequest.id, rejectReason);
      toast.success('تم رفض الطلب');
      fetchData();
      setRejectModalOpen(false);
      setSelectedRequest(null);
      setRejectReason('');
    } catch (error) {
      toast.error('حدث خطأ أثناء رفض الطلب');
    }
  };

  const handleApproveDelivery = async (requestId: number) => {
    try {
      await requestService.approveDeliveryRequest(requestId);
      toast.success('تمت الموافقة على الطلب بنجاح');
      fetchData();
      setSelectedRequest(null);
    } catch (error) {
      toast.error('حدث خطأ أثناء الموافقة');
    }
  };

  const handleRejectDelivery = async () => {
    if (!selectedRequest || !rejectReason) {
      toast.error('يرجى إدخال سبب الرفض');
      return;
    }

    try {
      await requestService.rejectDeliveryRequest(selectedRequest.id, rejectReason);
      toast.success('تم رفض الطلب');
      fetchData();
      setRejectModalOpen(false);
      setSelectedRequest(null);
      setRejectReason('');
    } catch (error) {
      toast.error('حدث خطأ أثناء رفض الطلب');
    }
  };

  const getStatusBadge = (status: string) => {
    switch (status) {
      case 'approved':
        return <span className="px-3 py-1 bg-green-500/20 text-green-400 rounded-full text-sm flex items-center gap-1">
          <CheckCircle className="w-3 h-3" /> معتمد
        </span>;
      case 'pending':
        return <span className="px-3 py-1 bg-yellow-500/20 text-yellow-400 rounded-full text-sm flex items-center gap-1">
          <Clock className="w-3 h-3" /> قيد المراجعة
        </span>;
      case 'rejected':
        return <span className="px-3 py-1 bg-red-500/20 text-red-400 rounded-full text-sm flex items-center gap-1">
          <XCircle className="w-3 h-3" /> مرفوض
        </span>;
      default:
        return <span className="px-3 py-1 bg-gray-500/20 text-gray-400 rounded-full text-sm">{status}</span>;
    }
  };

  const filteredUsers = users.filter(u =>
    u.name.toLowerCase().includes(searchTerm.toLowerCase()) ||
    u.email.toLowerCase().includes(searchTerm.toLowerCase())
  );

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-900 via-purple-900 to-gray-900">
      {/* Header */}
      <header className="glass sticky top-0 z-50">
        <div className="max-w-7xl mx-auto px-6 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-4">
              <div className="w-12 h-12 bg-gradient-to-br from-red-500 to-orange-500 rounded-xl flex items-center justify-center">
                <LayoutDashboard className="w-6 h-6 text-white" />
              </div>
              <div>
                <h1 className="text-2xl font-bold text-white">لوحة التحكم</h1>
                <p className="text-white/50 text-sm">إدارة السوق والمستخدمين</p>
              </div>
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
        {/* Tabs */}
        <div className="flex gap-2 mb-8 overflow-x-auto pb-2">
          {[
            { id: 'dashboard', label: 'الرئيسية', icon: LayoutDashboard, badge: requestStats?.total_pending },
            { id: 'store-requests', label: 'طلبات المتاجر', icon: Store, badge: requestStats?.merchants.pending },
            { id: 'delivery-requests', label: 'طلبات التوصيل', icon: Truck, badge: requestStats?.delivery.pending },
            { id: 'users', label: 'المستخدمين', icon: Users },
          ].map((tab) => (
            <button
              key={tab.id}
              onClick={() => setActiveTab(tab.id)}
              className={`flex items-center gap-2 px-6 py-3 rounded-xl font-medium transition-all whitespace-nowrap ${
                activeTab === tab.id
                  ? 'bg-gradient-to-r from-blue-600 to-purple-600 text-white'
                  : 'glass text-white/70 hover:text-white'
              }`}
            >
              <tab.icon className="w-5 h-5" />
              {tab.label}
              {tab.badge !== undefined && tab.badge > 0 && (
                <span className="bg-red-500 text-white text-xs px-2 py-0.5 rounded-full animate-pulse">
                  {tab.badge}
                </span>
              )}
            </button>
          ))}
        </div>

        {/* Dashboard Tab */}
        {activeTab === 'dashboard' && requestStats && (
          <div className="space-y-6">
            {/* Stats Grid */}
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
              <div className="glass rounded-2xl p-6">
                <div className="flex items-center justify-between mb-4">
                  <div className="w-12 h-12 bg-orange-500/20 rounded-xl flex items-center justify-center">
                    <AlertCircle className="w-6 h-6 text-orange-400" />
                  </div>
                  <TrendingUp className="w-5 h-5 text-green-400" />
                </div>
                <h3 className="text-4xl font-bold text-white">{requestStats.total_pending}</h3>
                <p className="text-white/50">طلبات معلقة</p>
              </div>

              <div className="glass rounded-2xl p-6">
                <div className="flex items-center justify-between mb-4">
                  <div className="w-12 h-12 bg-green-500/20 rounded-xl flex items-center justify-center">
                    <CheckCircle className="w-6 h-6 text-green-400" />
                  </div>
                  <TrendingUp className="w-5 h-5 text-green-400" />
                </div>
                <h3 className="text-4xl font-bold text-white">{requestStats.total_approved}</h3>
                <p className="text-white/50">طلبات معتمدة</p>
              </div>

              <div className="glass rounded-2xl p-6">
                <div className="flex items-center justify-between mb-4">
                  <div className="w-12 h-12 bg-purple-500/20 rounded-xl flex items-center justify-center">
                    <Store className="w-6 h-6 text-purple-400" />
                  </div>
                  <TrendingUp className="w-5 h-5 text-green-400" />
                </div>
                <h3 className="text-4xl font-bold text-white">{requestStats.merchants.pending}</h3>
                <p className="text-white/50">طلبات متاجر معلقة</p>
              </div>

              <div className="glass rounded-2xl p-6">
                <div className="flex items-center justify-between mb-4">
                  <div className="w-12 h-12 bg-teal-500/20 rounded-xl flex items-center justify-center">
                    <Truck className="w-6 h-6 text-teal-400" />
                  </div>
                  <TrendingUp className="w-5 h-5 text-green-400" />
                </div>
                <h3 className="text-4xl font-bold text-white">{requestStats.delivery.pending}</h3>
                <p className="text-white/50">طلبات توصيل معلقة</p>
              </div>
            </div>

            {/* Quick Actions */}
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
              <button
                onClick={() => setActiveTab('store-requests')}
                className="glass rounded-2xl p-6 hover:bg-white/10 transition-all group"
              >
                <div className="flex items-center justify-between">
                  <div className="flex items-center gap-4">
                    <div className="w-14 h-14 bg-purple-500/20 rounded-xl flex items-center justify-center group-hover:scale-110 transition-transform">
                      <Store className="w-7 h-7 text-purple-400" />
                    </div>
                    <div className="text-right">
                      <h4 className="text-white font-bold text-lg">طلبات المتاجر</h4>
                      <p className="text-white/50 text-sm">مراجعة واعتماد طلبات إنشاء المتاجر</p>
                    </div>
                  </div>
                  <ChevronRight className="w-6 h-6 text-white/30 group-hover:text-white group-hover:translate-x-1 transition-all" />
                </div>
                <div className="mt-4 pt-4 border-t border-white/10 flex items-center justify-between">
                  <span className="text-3xl font-bold text-purple-400">{requestStats.merchants.pending}</span>
                  <span className="text-white/50 text-sm">طلب في انتظار المراجعة</span>
                </div>
              </button>

              <button
                onClick={() => setActiveTab('delivery-requests')}
                className="glass rounded-2xl p-6 hover:bg-white/10 transition-all group"
              >
                <div className="flex items-center justify-between">
                  <div className="flex items-center gap-4">
                    <div className="w-14 h-14 bg-teal-500/20 rounded-xl flex items-center justify-center group-hover:scale-110 transition-transform">
                      <Truck className="w-7 h-7 text-teal-400" />
                    </div>
                    <div className="text-right">
                      <h4 className="text-white font-bold text-lg">طلبات التوصيل</h4>
                      <p className="text-white/50 text-sm">مراجعة واعتماد طلبات مندوبي التوصيل</p>
                    </div>
                  </div>
                  <ChevronRight className="w-6 h-6 text-white/30 group-hover:text-white group-hover:translate-x-1 transition-all" />
                </div>
                <div className="mt-4 pt-4 border-t border-white/10 flex items-center justify-between">
                  <span className="text-3xl font-bold text-teal-400">{requestStats.delivery.pending}</span>
                  <span className="text-white/50 text-sm">طلب في انتظار المراجعة</span>
                </div>
              </button>
            </div>

            {/* Recent Activity */}
            <div className="glass rounded-2xl p-6">
              <h3 className="text-xl font-bold text-white mb-6 flex items-center gap-2">
                <Inbox className="w-5 h-5" />
                ملخص الطلبات
              </h3>
              <div className="grid grid-cols-2 md:grid-cols-6 gap-4 text-center">
                <div className="p-4 bg-white/5 rounded-xl">
                  <div className="text-2xl font-bold text-purple-400">{requestStats.merchants.pending}</div>
                  <div className="text-white/50 text-sm">متاجر معلقة</div>
                </div>
                <div className="p-4 bg-white/5 rounded-xl">
                  <div className="text-2xl font-bold text-green-400">{requestStats.merchants.approved}</div>
                  <div className="text-white/50 text-sm">متاجر معتمدة</div>
                </div>
                <div className="p-4 bg-white/5 rounded-xl">
                  <div className="text-2xl font-bold text-red-400">{requestStats.merchants.rejected}</div>
                  <div className="text-white/50 text-sm">متاجر مرفوضة</div>
                </div>
                <div className="p-4 bg-white/5 rounded-xl">
                  <div className="text-2xl font-bold text-teal-400">{requestStats.delivery.pending}</div>
                  <div className="text-white/50 text-sm">توصيل معلقة</div>
                </div>
                <div className="p-4 bg-white/5 rounded-xl">
                  <div className="text-2xl font-bold text-green-400">{requestStats.delivery.approved}</div>
                  <div className="text-white/50 text-sm">توصيل معتمد</div>
                </div>
                <div className="p-4 bg-white/5 rounded-xl">
                  <div className="text-2xl font-bold text-red-400">{requestStats.delivery.rejected}</div>
                  <div className="text-white/50 text-sm">توصيل مرفوض</div>
                </div>
              </div>
            </div>
          </div>
        )}

        {/* Store Requests Tab */}
        {activeTab === 'store-requests' && (
          <div className="space-y-6">
            <div className="glass rounded-2xl p-6">
              <div className="flex items-center justify-between mb-6">
                <h3 className="text-xl font-bold text-white flex items-center gap-2">
                  <Store className="w-5 h-5 text-purple-400" />
                  طلبات إنشاء المتاجر
                </h3>
                <div className="flex items-center gap-4">
                  <select
                    value={statusFilter}
                    onChange={(e) => setStatusFilter(e.target.value)}
                    className="input-field w-48"
                  >
                    <option value="">جميع الحالات</option>
                    <option value="pending">قيد المراجعة</option>
                    <option value="approved">معتمد</option>
                    <option value="rejected">مرفوض</option>
                  </select>
                  <button
                    onClick={() => fetchData()}
                    className="btn-secondary flex items-center gap-2"
                  >
                    <RefreshCw className="w-4 h-4" />
                    تحديث
                  </button>
                </div>
              </div>

              {isLoading ? (
                <div className="flex items-center justify-center py-12">
                  <div className="animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-blue-500"></div>
                </div>
              ) : storeRequests.length === 0 ? (
                <div className="text-center py-12">
                  <Store className="w-16 h-16 text-white/20 mx-auto mb-4" />
                  <p className="text-white/50 text-lg">لا توجد طلبات</p>
                </div>
              ) : (
                <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
                  {storeRequests.map((request) => (
                    <div key={request.id} className="bg-white/5 rounded-xl p-6">
                      <div className="flex items-center gap-4 mb-4">
                        <div className="w-12 h-12 bg-purple-500/20 rounded-full flex items-center justify-center">
                          <Store className="w-6 h-6 text-purple-400" />
                        </div>
                        <div>
                          <h4 className="text-white font-bold">{request.store_name}</h4>
                          <p className="text-white/50 text-sm">{request.owner_name}</p>
                        </div>
                      </div>

                      <div className="space-y-2 text-sm mb-4">
                        <div className="flex justify-between">
                          <span className="text-white/50">البريد:</span>
                          <span className="text-white" dir="ltr">{request.owner_email}</span>
                        </div>
                        <div className="flex justify-between">
                          <span className="text-white/50">الهاتف:</span>
                          <span className="text-white" dir="ltr">{request.owner_phone || '-'}</span>
                        </div>
                        <div className="flex justify-between">
                          <span className="text-white/50">العنوان:</span>
                          <span className="text-white">{request.store_address}</span>
                        </div>
                      </div>

                      <p className="text-white/70 text-sm mb-4 line-clamp-2">
                        {request.store_description}
                      </p>

                      <div className="flex items-center justify-between pt-4 border-t border-white/10">
                        {getStatusBadge(request.status)}
                        {request.status === 'pending' && (
                          <div className="flex gap-2">
                            <button
                              onClick={() => handleApproveStore(request.id)}
                              className="p-2 bg-green-500/20 text-green-400 rounded-lg hover:bg-green-500/30 transition-colors"
                              title="موافقة"
                            >
                              <Check className="w-4 h-4" />
                            </button>
                            <button
                              onClick={() => {
                                setSelectedRequest(request);
                                setRejectModalOpen(true);
                              }}
                              className="p-2 bg-red-500/20 text-red-400 rounded-lg hover:bg-red-500/30 transition-colors"
                              title="رفض"
                            >
                              <X className="w-4 h-4" />
                            </button>
                          </div>
                        )}
                      </div>
                    </div>
                  ))}
                </div>
              )}
            </div>
          </div>
        )}

        {/* Delivery Requests Tab */}
        {activeTab === 'delivery-requests' && (
          <div className="space-y-6">
            <div className="glass rounded-2xl p-6">
              <div className="flex items-center justify-between mb-6">
                <h3 className="text-xl font-bold text-white flex items-center gap-2">
                  <Truck className="w-5 h-5 text-teal-400" />
                  طلبات مندوبي التوصيل
                </h3>
                <div className="flex items-center gap-4">
                  <select
                    value={statusFilter}
                    onChange={(e) => setStatusFilter(e.target.value)}
                    className="input-field w-48"
                  >
                    <option value="">جميع الحالات</option>
                    <option value="pending">قيد المراجعة</option>
                    <option value="approved">معتمد</option>
                    <option value="rejected">مرفوض</option>
                  </select>
                  <button
                    onClick={() => fetchData()}
                    className="btn-secondary flex items-center gap-2"
                  >
                    <RefreshCw className="w-4 h-4" />
                    تحديث
                  </button>
                </div>
              </div>

              {isLoading ? (
                <div className="flex items-center justify-center py-12">
                  <div className="animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-blue-500"></div>
                </div>
              ) : deliveryRequests.length === 0 ? (
                <div className="text-center py-12">
                  <Truck className="w-16 h-16 text-white/20 mx-auto mb-4" />
                  <p className="text-white/50 text-lg">لا توجد طلبات</p>
                </div>
              ) : (
                <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
                  {deliveryRequests.map((request) => (
                    <div key={request.id} className="bg-white/5 rounded-xl p-6">
                      <div className="flex items-center gap-4 mb-4">
                        <div className="w-12 h-12 bg-teal-500/20 rounded-full flex items-center justify-center">
                          <Truck className="w-6 h-6 text-teal-400" />
                        </div>
                        <div>
                          <h4 className="text-white font-bold">{request.full_name}</h4>
                          <p className="text-white/50 text-sm">{request.vehicle_type}</p>
                        </div>
                      </div>

                      <div className="space-y-2 text-sm mb-4">
                        <div className="flex justify-between">
                          <span className="text-white/50">الهاتف:</span>
                          <span className="text-white" dir="ltr">{request.phone}</span>
                        </div>
                        <div className="flex justify-between">
                          <span className="text-white/50">المركبة:</span>
                          <span className="text-white">{request.vehicle_model || request.vehicle_type}</span>
                        </div>
                        <div className="flex justify-between">
                          <span className="text-white/50">الرخصة:</span>
                          <span className="text-white" dir="ltr">{request.license_number}</span>
                        </div>
                        {request.experience_years && (
                          <div className="flex justify-between">
                            <span className="text-white/50">الخبرة:</span>
                            <span className="text-white">{request.experience_years} سنة</span>
                          </div>
                        )}
                      </div>

                      <div className="flex items-center justify-between pt-4 border-t border-white/10">
                        {getStatusBadge(request.status)}
                        {request.status === 'pending' && (
                          <div className="flex gap-2">
                            <button
                              onClick={() => handleApproveDelivery(request.id)}
                              className="p-2 bg-green-500/20 text-green-400 rounded-lg hover:bg-green-500/30 transition-colors"
                              title="موافقة"
                            >
                              <Check className="w-4 h-4" />
                            </button>
                            <button
                              onClick={() => {
                                setSelectedRequest(request);
                                setRejectModalOpen(true);
                              }}
                              className="p-2 bg-red-500/20 text-red-400 rounded-lg hover:bg-red-500/30 transition-colors"
                              title="رفض"
                            >
                              <X className="w-4 h-4" />
                            </button>
                          </div>
                        )}
                      </div>
                    </div>
                  ))}
                </div>
              )}
            </div>
          </div>
        )}

        {/* Users Tab */}
        {activeTab === 'users' && (
          <div className="glass rounded-2xl p-6">
            <div className="flex items-center justify-between mb-6">
              <h3 className="text-xl font-bold text-white flex items-center gap-2">
                <Users className="w-5 h-5" />
                جميع المستخدمين
              </h3>
              <div className="relative">
                <Search className="absolute right-3 top-1/2 -translate-y-1/2 w-5 h-5 text-white/50" />
                <input
                  type="text"
                  placeholder="بحث..."
                  value={searchTerm}
                  onChange={(e) => setSearchTerm(e.target.value)}
                  className="input-field pr-10 w-64"
                />
              </div>
            </div>

            {isLoading ? (
              <div className="flex items-center justify-center py-12">
                <div className="animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-blue-500"></div>
              </div>
            ) : (
              <div className="table-container">
                <table className="data-table">
                  <thead>
                    <tr>
                      <th>الاسم</th>
                      <th>البريد الإلكتروني</th>
                      <th>الدور</th>
                      <th>الحالة</th>
                      <th>رقم الهاتف</th>
                    </tr>
                  </thead>
                  <tbody>
                    {filteredUsers.map((u) => (
                      <tr key={u.id}>
                        <td className="text-white font-medium">{u.name}</td>
                        <td className="text-white/70" dir="ltr">{u.email}</td>
                        <td>
                          <span className={`px-3 py-1 rounded-full text-sm ${
                            u.role === 'admin' ? 'bg-red-500/20 text-red-400' :
                            u.role === 'merchant' ? 'bg-purple-500/20 text-purple-400' :
                            u.role === 'delivery' ? 'bg-teal-500/20 text-teal-400' :
                            'bg-blue-500/20 text-blue-400'
                          }`}>
                            {u.role === 'admin' ? 'مسؤول' :
                             u.role === 'merchant' ? 'تاجر' :
                             u.role === 'delivery' ? 'مندوب' : 'عميل'}
                          </span>
                        </td>
                        <td>{getStatusBadge(u.status)}</td>
                        <td className="text-white/70">{u.phone || '-'}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            )}
          </div>
        )}
      </main>

      {/* Reject Modal */}
      {rejectModalOpen && selectedRequest && (
        <div className="fixed inset-0 bg-black/50 backdrop-blur-sm z-50 flex items-center justify-center p-4">
          <div className="glass rounded-2xl p-6 max-w-md w-full">
            <h3 className="text-xl font-bold text-white mb-4 flex items-center gap-2">
              <X className="w-5 h-5 text-red-400" />
              رفض الطلب
            </h3>
            <p className="text-white/70 mb-4">
              يرجى إدخال سبب الرفض:
            </p>
            <textarea
              value={rejectReason}
              onChange={(e) => setRejectReason(e.target.value)}
              placeholder="اكتب سبب الرفض..."
              className="input-field min-h-[100px] mb-4"
            />
            <div className="flex gap-3">
              <button
                onClick={selectedRequest.store_name ? handleRejectStore : handleRejectDelivery}
                className="flex-1 py-3 bg-red-500 text-white rounded-xl hover:bg-red-600 transition-colors"
              >
                تأكيد الرفض
              </button>
              <button
                onClick={() => {
                  setRejectModalOpen(false);
                  setSelectedRequest(null);
                  setRejectReason('');
                }}
                className="flex-1 py-3 bg-white/10 text-white rounded-xl hover:bg-white/20 transition-colors"
              >
                إلغاء
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default AdminDashboard;
