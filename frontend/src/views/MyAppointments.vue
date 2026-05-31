<template>
  <div>
    <section class="relative h-72 md:h-80 overflow-hidden">
      <img
        src="https://images.unsplash.com/photo-1560066984-138dadb4c035?w=1920&q=80"
        alt="Мои записи"
        class="absolute inset-0 w-full h-full object-cover"
      />
      <div class="absolute inset-0 bg-gradient-to-t from-black/70 via-black/40 to-black/20"></div>
      <div class="absolute inset-0 flex flex-col justify-end p-8 md:p-16 lg:p-20">
        <p class="font-body text-xs font-semibold tracking-widest uppercase text-primary-300 mb-3">Личный кабинет</p>
        <h1 class="font-heading text-4xl md:text-5xl font-bold text-white drop-shadow-lg">Мои записи</h1>
      </div>
    </section>

    <div class="max-w-5xl mx-auto px-6 lg:px-10 py-16">
      <div class="flex flex-col sm:flex-row justify-between items-start sm:items-center gap-4 mb-10">
        <div class="flex gap-2">
          <button
            v-for="f in filters" :key="f.value"
            @click="activeFilter = f.value"
            class="font-body text-xs font-semibold tracking-widest uppercase px-5 py-2.5 border transition-all duration-300"
            :class="activeFilter === f.value
              ? 'bg-gray-900 text-white border-gray-900'
              : 'bg-transparent text-gray-500 border-gray-300 hover:border-gray-900 hover:text-gray-900'"
          >
            {{ f.label }}
          </button>
        </div>
        <router-link
          to="/new-appointment"
          class="font-body text-xs font-semibold tracking-widest uppercase bg-gray-900 text-white px-6 py-3 hover:bg-gray-800 transition-all duration-300"
        >
          + Новая запись
        </router-link>
      </div>

      <Loader v-if="loading" />

      <div v-else-if="filtered.length" class="space-y-0">
        <div
          v-for="(a, idx) in filtered"
          :key="a.id"
          class="flex flex-col md:flex-row md:items-center gap-5 py-7"
          :class="idx < filtered.length - 1 ? 'border-b border-gray-100' : ''"
        >
          <div class="md:w-28 shrink-0 text-center md:text-left">
            <p class="font-body text-2xl font-bold text-gray-900">{{ dayNum(a.appointment_date) }}</p>
            <p class="font-body text-xs text-gray-400 uppercase">{{ monthName(a.appointment_date) }}</p>
          </div>

          <div class="hidden md:block w-px h-14 bg-gray-200"></div>

          <div class="flex-1 min-w-0">
            <h3 class="font-body text-base font-semibold text-gray-900 mb-1">{{ a.service_name }}</h3>
            <p class="font-body text-sm text-gray-400">
              Мастер: <span class="text-gray-600">{{ a.master_name }}</span>
            </p>
            <div class="flex items-center gap-3 mt-2">
              <div class="flex items-center gap-1.5 text-gray-400">
                <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" d="M12 6v6h4.5m4.5 0a9 9 0 1 1-18 0 9 9 0 0 1 18 0Z" />
                </svg>
                <span class="font-body text-xs">{{ a.start_time?.slice(0, 5) }} — {{ a.end_time?.slice(0, 5) }}</span>
              </div>
              <p v-if="a.comment" class="font-body text-xs text-gray-300 truncate max-w-xs">{{ a.comment }}</p>
            </div>
          </div>

          <div class="flex items-center gap-4 shrink-0">
            <span
              class="font-body text-[10px] font-semibold tracking-widest uppercase px-3 py-1.5"
              :class="statusClass(a.status)"
            >
              {{ statusLabel(a.status) }}
            </span>
            <button
              v-if="a.status === 'created' || a.status === 'approved'"
              @click="handleCancel(a.id)"
              class="font-body text-xs font-semibold tracking-wider uppercase text-red-400 border-b border-red-400 pb-0.5 hover:text-red-600 hover:border-red-600 transition-colors"
            >
              Отменить
            </button>
          </div>
        </div>
      </div>

      <div v-else class="text-center py-24">
        <div class="w-20 h-20 mx-auto mb-6 rounded-full bg-primary-50 flex items-center justify-center">
          <svg class="w-9 h-9 text-primary-400" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" d="M6.75 3v2.25M17.25 3v2.25M3 18.75V7.5a2.25 2.25 0 0 1 2.25-2.25h13.5A2.25 2.25 0 0 1 21 7.5v11.25m-18 0A2.25 2.25 0 0 0 5.25 21h13.5A2.25 2.25 0 0 0 21 18.75m-18 0v-7.5A2.25 2.25 0 0 1 5.25 9h13.5A2.25 2.25 0 0 1 21 11.25v7.5" />
          </svg>
        </div>
        <h3 class="font-heading text-2xl font-bold text-gray-900 mb-2">Записей пока нет</h3>
        <p class="font-body text-sm text-gray-400 mb-8">Запишитесь к нашим мастерам прямо сейчас</p>
        <router-link
          to="/new-appointment"
          class="inline-block font-body text-xs font-semibold tracking-widest uppercase border border-gray-900 text-gray-900 px-8 py-3.5 hover:bg-gray-900 hover:text-white transition-all duration-300"
        >
          Записаться
        </router-link>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { getMyAppointments, cancelAppointment } from '../api/appointments'
import { useToast } from '../composables/useToast'
import Loader from '../components/Loader.vue'

const toast = useToast()
const appointments = ref([])
const loading = ref(true)
const activeFilter = ref('all')

const filters = [
  { value: 'all', label: 'Все' },
  { value: 'active', label: 'Активные' },
  { value: 'completed', label: 'Завершённые' },
  { value: 'cancelled', label: 'Отменённые' },
]

const filtered = computed(() => {
  if (activeFilter.value === 'all') return appointments.value
  if (activeFilter.value === 'active') return appointments.value.filter(a => a.status === 'created' || a.status === 'approved')
  return appointments.value.filter(a => a.status === activeFilter.value)
})

function dayNum(d) {
  return new Date(d).getDate()
}

function monthName(d) {
  return new Date(d).toLocaleDateString('ru-RU', { month: 'short' })
}

function statusLabel(s) {
  return { created: 'Ожидает', approved: 'Подтверждена', cancelled: 'Отменена', completed: 'Завершена' }[s] || s
}

function statusClass(s) {
  return {
    created: 'bg-blue-50 text-blue-600 border border-blue-200',
    approved: 'bg-green-50 text-green-600 border border-green-200',
    cancelled: 'bg-red-50 text-red-400 border border-red-200',
    completed: 'bg-gray-50 text-gray-500 border border-gray-200',
  }[s] || 'bg-gray-50 text-gray-500 border border-gray-200'
}

async function load() {
  loading.value = true
  try { appointments.value = (await getMyAppointments()).data } catch {} finally { loading.value = false }
}

async function handleCancel(id) {
  try {
    await cancelAppointment(id)
    toast.success('Запись отменена')
    await load()
  } catch (e) { toast.error(e.response?.data?.detail || 'Ошибка') }
}

onMounted(load)
</script>
