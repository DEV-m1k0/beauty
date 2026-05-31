import apiClient from './client'

export const getWorkingHours = (masterId) => apiClient.get(`/working-hours/master/${masterId}`)
export const createWorkingHour = (data) => apiClient.post('/working-hours', data)
export const updateWorkingHour = (id, data) => apiClient.put(`/working-hours/${id}`, data)
export const deleteWorkingHour = (id) => apiClient.delete(`/working-hours/${id}`)
