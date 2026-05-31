import apiClient from './client'

export const getReviews = () => apiClient.get('/reviews')
export const createReview = (data) => apiClient.post('/reviews', data)
export const deleteReview = (id) => apiClient.delete(`/reviews/${id}`)
