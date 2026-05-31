import apiClient from './client'

export const getServices = (categoryId) => {
  const params = categoryId ? { category_id: categoryId } : {}
  return apiClient.get('/services', { params })
}
export const getService = (id) => apiClient.get(`/services/${id}`)
export const createService = (data) => apiClient.post('/services', data)
export const updateService = (id, data) => apiClient.put(`/services/${id}`, data)
export const deleteService = (id) => apiClient.delete(`/services/${id}`)
