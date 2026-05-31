import apiClient from './client'

export async function askAi(question) {
  const { data } = await apiClient.post('/ai/advisor', { question })
  return data
}
