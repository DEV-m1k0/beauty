<template>
  <div class="max-w-6xl mx-auto px-4 py-10">
    <h1 class="text-3xl font-bold mb-6">Все записи</h1>

    <Loader v-if="loading" />
    <div v-else class="overflow-x-auto">
      <table class="w-full text-sm">
        <thead class="bg-gray-50">
          <tr>
            <th class="text-left p-3">#</th>
            <th class="text-left p-3">Клиент</th>
            <th class="text-left p-3">Мастер</th>
            <th class="text-left p-3">Услуга</th>
            <th class="text-left p-3">Дата</th>
            <th class="text-left p-3">Время</th>
            <th class="text-center p-3">Статус</th>
            <th class="p-3"></th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="a in appointments" :key="a.id" class="border-t">
            <td class="p-3">{{ a.id }}</td>
            <td class="p-3">{{ a.client_name }}</td>
            <td class="p-3">{{ a.master_name }}</td>
            <td class="p-3">{{ a.service_name }}</td>
            <td class="p-3">{{ a.appointment_date }}</td>
            <td class="p-3">{{ a.start_time?.slice(0,5) }} — {{ a.end_time?.slice(0,5) }}</td>
            <td class="p-3 text-center">
              <span :class="statusClass(a.status)" class="px-2 py-0.5 rounded-full text-xs font-medium">
                {{ statusLabel(a.status) }}
              </span>
            </td>
            <td class="p-3 text-right">
              <div v-if="a.status !== 'cancelled' && a.status !== 'completed'" class="flex gap-1 justify-end">
                <button @click="changeStatus(a.id, 'approved')" class="text-[10px] font-body font-semibold tracking-wide uppercase px-2 py-1 border border-green-400 text-green-600 hover:bg-green-500 hover:text-white transition-colors">Подтв.</button>
                <button @click="changeStatus(a.id, 'completed')" class="text-[10px] font-body font-semibold tracking-wide uppercase px-2 py-1 border border-gray-400 text-gray-600 hover:bg-gray-900 hover:text-white transition-colors">Заверш.</button>
                <button @click="changeStatus(a.id, 'cancelled')" class="text-[10px] font-body font-semibold tracking-wide uppercase px-2 py-1 border border-red-400 text-red-500 hover:bg-red-500 hover:text-white transition-colors">Отмена</button>
              </div>
            </td>
          </tr>
        </tbody>
      </table>
      <p v-if="!appointments.length" class="text-gray-400 text-center py-8">Записей нет</p>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { getAllAppointments, updateAppointmentStatus } from '../../api/appointments'
import { useToast } from '../../composables/useToast'
import Loader from '../../components/Loader.vue'

const toast = useToast()
const appointments = ref([])
const loading = ref(true)

function statusLabel(s) {
  return { created: 'Создана', approved: 'Подтверждена', cancelled: 'Отменена', completed: 'Завершена' }[s] || s
}
function statusClass(s) {
  return {
    created: 'bg-blue-100 text-blue-700', approved: 'bg-green-100 text-green-700',
    cancelled: 'bg-red-100 text-red-700', completed: 'bg-gray-100 text-gray-700',
  }[s] || 'bg-gray-100'
}

async function load() {
  loading.value = true
  try { appointments.value = (await getAllAppointments()).data } catch {} finally { loading.value = false }
}

async function changeStatus(id, status) {
  if (!status) return
  try {
    await updateAppointmentStatus(id, { status })
    toast.success('Статус обновлён')
    await load()
  } catch (e) { toast.error(e.response?.data?.detail || 'Ошибка') }
}

onMounted(load)
</script>
