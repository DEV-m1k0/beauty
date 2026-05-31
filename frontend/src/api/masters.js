import apiClient from './client'

export const getMasters = () => apiClient.get('/masters')
export const getMaster = (id) => apiClient.get(`/masters/${id}`)
export const getMasterSchedule = (id) => apiClient.get(`/masters/${id}/schedule`)
export const createMaster = (data) => apiClient.post('/masters', data)
export const updateMaster = (id, data) => apiClient.put(`/masters/${id}`, data)
