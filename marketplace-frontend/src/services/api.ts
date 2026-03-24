import axios from 'axios';

const API_URL = 'http://localhost:8000/api/v1';

const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// إضافة رمز JWT للطلبات
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// معالجة الاستجابات
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('token');
      localStorage.removeItem('user');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

// خدمات المصادقة
export const authService = {
  login: (email: string, password: string) =>
    api.post('/auth/login', { email, password }),

  register: (data: any) =>
    api.post('/auth/register', data),

  forgotPassword: (email: string) =>
    api.post('/auth/forgot-password', { email }),

  resetPassword: (token: string, newPassword: string) =>
    api.post('/auth/reset-password', { token, new_password: newPassword }),

  changePassword: (currentPassword: string, newPassword: string) =>
    api.post('/auth/change-password', { current_password: currentPassword, new_password: newPassword }),
};

// خدمات المستخدم
export const userService = {
  getCurrentUser: () => api.get('/users/me'),
  updateProfile: (data: any) => api.put('/users/profile', data),
};

// خدمات المسؤول
export const adminService = {
  getStats: () => api.get('/admin/dashboard/stats'),
  getUsers: (params?: any) => api.get('/admin/users', { params }),
  getUser: (id: number) => api.get(`/admin/users/${id}`),
  updateUserStatus: (userId: number, status: string, rejectionReason?: string) =>
    api.put(`/admin/users/${userId}/status`, { status, rejection_reason: rejectionReason }),
  updateUser: (userId: number, data: any) => api.put(`/admin/users/${userId}`, data),
  deleteUser: (userId: number) => api.delete(`/admin/users/${userId}`),
  getPendingMerchants: () => api.get('/admin/pending/merchants'),
  getPendingDelivery: () => api.get('/admin/pending/delivery'),
};

// خدمات الطلبات
export const requestService = {
  // طلبات المتاجر
  createStoreRequest: (data: any) => api.post('/requests/store/create', data),
  getMyStoreRequest: () => api.get('/requests/store/my'),
  getAllStoreRequests: (status?: string) =>
    api.get('/requests/store/all', { params: { status_filter: status } }),
  approveStoreRequest: (requestId: number) => api.put(`/requests/store/${requestId}/approve`),
  rejectStoreRequest: (requestId: number, reason: string) =>
    api.put(`/requests/store/${requestId}/reject`, { reason }),

  // طلبات التوصيل
  createDeliveryRequest: (data: any) => api.post('/requests/delivery/create', data),
  getMyDeliveryRequest: () => api.get('/requests/delivery/my'),
  getAllDeliveryRequests: (status?: string) =>
    api.get('/requests/delivery/all', { params: { status_filter: status } }),
  approveDeliveryRequest: (requestId: number) => api.put(`/requests/delivery/${requestId}/approve`),
  rejectDeliveryRequest: (requestId: number, reason: string) =>
    api.put(`/requests/delivery/${requestId}/reject`, { reason }),

  // الإحصائيات
  getRequestStats: () => api.get('/requests/stats'),
};

export default api;
