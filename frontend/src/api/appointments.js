import apiClient from './client'

export const getMyAppointments = () => apiClient.get('/appointments/my')
export const getMasterAppointments = () => apiClient.get('/appointments/master/my')
export const getAllAppointments = () => apiClient.get('/appointments')
export const createAppointment = (data) => apiClient.post('/appointments', data)
export const cancelAppointment = (id) => apiClient.put(`/appointments/${id}/cancel`)
export const updateAppointmentStatus = (id, data) => apiClient.put(`/appointments/${id}/status`, data)
