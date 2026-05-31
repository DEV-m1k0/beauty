<template>
  <div>
    <section class="relative h-72 md:h-80 overflow-hidden">
      <img
        src="https://images.unsplash.com/photo-1522337360788-8b13dee7a37e?w=1920&q=80"
        alt="Профиль"
        class="absolute inset-0 w-full h-full object-cover"
      />
      <div class="absolute inset-0 bg-gradient-to-t from-black/70 via-black/40 to-black/20"></div>
      <div class="absolute inset-0 flex flex-col justify-end p-8 md:p-16 lg:p-20">
        <p class="font-body text-xs font-semibold tracking-widest uppercase text-primary-300 mb-3">Личный кабинет</p>
        <h1 class="font-heading text-4xl md:text-5xl font-bold text-white drop-shadow-lg">Профиль</h1>
      </div>
    </section>

    <div v-if="auth.user" class="max-w-5xl mx-auto px-6 lg:px-10 py-16">
      <div class="grid grid-cols-1 lg:grid-cols-3 gap-12">

        <div class="lg:col-span-1">
          <div class="bg-white border border-gray-100 p-8 text-center">
            <div class="w-24 h-24 mx-auto mb-5 rounded-full bg-primary-50 flex items-center justify-center">
              <span class="font-body text-2xl font-bold text-primary-500">{{ initials }}</span>
            </div>
            <h2 class="font-heading text-2xl font-bold text-gray-900 mb-1">{{ auth.user.full_name }}</h2>
            <span
              class="inline-block font-body text-[10px] font-semibold tracking-widest uppercase px-3 py-1.5 mt-2"
              :class="roleClass"
            >
              {{ roleLabel }}
            </span>

            <div class="mt-8 pt-6 border-t border-gray-100 space-y-3">
              <router-link
                to="/my-appointments"
                class="flex items-center gap-3 px-4 py-3 hover:bg-gray-50 transition-colors group"
              >
                <svg class="w-5 h-5 text-gray-300 group-hover:text-primary-500 transition-colors" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" d="M6.75 3v2.25M17.25 3v2.25M3 18.75V7.5a2.25 2.25 0 0 1 2.25-2.25h13.5A2.25 2.25 0 0 1 21 7.5v11.25m-18 0A2.25 2.25 0 0 0 5.25 21h13.5A2.25 2.25 0 0 0 21 18.75m-18 0v-7.5A2.25 2.25 0 0 1 5.25 9h13.5A2.25 2.25 0 0 1 21 11.25v7.5" />
                </svg>
                <span class="font-body text-sm text-gray-600 group-hover:text-gray-900 transition-colors">Мои записи</span>
              </router-link>
              <router-link
                to="/new-appointment"
                class="flex items-center gap-3 px-4 py-3 hover:bg-gray-50 transition-colors group"
              >
                <svg class="w-5 h-5 text-gray-300 group-hover:text-primary-500 transition-colors" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" d="M12 4.5v15m7.5-7.5h-15" />
                </svg>
                <span class="font-body text-sm text-gray-600 group-hover:text-gray-900 transition-colors">Новая запись</span>
              </router-link>
              <router-link
                to="/reviews"
                class="flex items-center gap-3 px-4 py-3 hover:bg-gray-50 transition-colors group"
              >
                <svg class="w-5 h-5 text-gray-300 group-hover:text-primary-500 transition-colors" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" d="M7.5 8.25h9m-9 3H12m-9.75 1.51c0 1.6 1.123 2.994 2.707 3.227 1.087.16 2.185.283 3.293.369V21l4.076-4.076a1.526 1.526 0 0 1 1.037-.443 48.282 48.282 0 0 0 5.68-.494c1.584-.233 2.707-1.626 2.707-3.228V6.741c0-1.602-1.123-2.995-2.707-3.228A48.394 48.394 0 0 0 12 3c-2.392 0-4.744.175-7.043.513C3.373 3.746 2.25 5.14 2.25 6.741v6.018Z" />
                </svg>
                <span class="font-body text-sm text-gray-600 group-hover:text-gray-900 transition-colors">Отзывы</span>
              </router-link>
            </div>

            <button
              @click="handleLogout"
              class="w-full mt-6 font-body text-xs font-semibold tracking-widest uppercase text-red-400 border border-red-200 px-6 py-3 hover:bg-red-500 hover:text-white hover:border-red-500 transition-all duration-300"
            >
              Выйти
            </button>
          </div>
        </div>

        <div class="lg:col-span-2 space-y-8">
          <div class="bg-white border border-gray-100 p-8">
            <h3 class="font-body text-xs font-semibold tracking-widest uppercase text-gray-400 mb-6">Личные данные</h3>
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-6">
              <div>
                <p class="font-body text-xs text-gray-400 mb-1">Полное имя</p>
                <p class="font-body text-sm font-medium text-gray-900">{{ auth.user.full_name }}</p>
              </div>
              <div>
                <p class="font-body text-xs text-gray-400 mb-1">Email</p>
                <p class="font-body text-sm font-medium text-gray-900">{{ auth.user.email }}</p>
              </div>
              <div>
                <p class="font-body text-xs text-gray-400 mb-1">Телефон</p>
                <p class="font-body text-sm font-medium text-gray-900">{{ auth.user.phone || 'Не указан' }}</p>
              </div>
              <div>
                <p class="font-body text-xs text-gray-400 mb-1">Роль</p>
                <p class="font-body text-sm font-medium text-gray-900">{{ roleLabel }}</p>
              </div>
            </div>
          </div>

          <div class="bg-white border border-gray-100 p-8">
            <div class="flex justify-between items-center mb-6">
              <h3 class="font-body text-xs font-semibold tracking-widest uppercase text-gray-400">Последние записи</h3>
              <router-link to="/my-appointments" class="font-body text-xs text-primary-500 hover:text-primary-700 font-medium">
                Все записи
              </router-link>
            </div>

            <Loader v-if="loadingAppts" />

            <div v-else-if="recentAppointments.length" class="space-y-0">
              <div
                v-for="(a, idx) in recentAppointments"
                :key="a.id"
                class="flex items-center justify-between py-4"
                :class="idx < recentAppointments.length - 1 ? 'border-b border-gray-50' : ''"
              >
                <div class="flex items-center gap-4">
                  <div class="w-10 h-10 bg-gray-50 flex items-center justify-center shrink-0">
                    <span class="font-body text-xs font-bold text-gray-400">{{ dayNum(a.appointment_date) }}</span>
                  </div>
                  <div>
                    <p class="font-body text-sm font-medium text-gray-900">{{ a.service_name }}</p>
                    <p class="font-body text-xs text-gray-400">{{ a.master_name }} · {{ a.start_time?.slice(0,5) }}</p>
                  </div>
                </div>
                <span
                  class="font-body text-[10px] font-semibold tracking-widest uppercase px-2.5 py-1"
                  :class="statusClass(a.status)"
                >
                  {{ statusLabel(a.status) }}
                </span>
              </div>
            </div>

            <p v-else class="font-body text-sm text-gray-300 text-center py-6">Записей пока нет</p>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'
import { getMyAppointments } from '../api/appointments'
import Loader from '../components/Loader.vue'

const auth = useAuthStore()
const router = useRouter()
const appointments = ref([])
const loadingAppts = ref(true)

const initials = computed(() =>
  auth.user?.full_name
    ?.split(' ')
    .map(w => w[0])
    .join('')
    .toUpperCase()
    .slice(0, 2) || '?'
)

const roleLabel = computed(() => {
  return { admin: 'Администратор', master: 'Мастер', client: 'Клиент' }[auth.user?.role] || auth.user?.role
})

const roleClass = computed(() => {
  return {
    admin: 'bg-red-50 text-red-500 border border-red-200',
    master: 'bg-blue-50 text-blue-500 border border-blue-200',
    client: 'bg-green-50 text-green-500 border border-green-200',
  }[auth.user?.role] || 'bg-gray-50 text-gray-500 border border-gray-200'
})

const recentAppointments = computed(() => appointments.value.slice(0, 5))

function dayNum(d) {
  return new Date(d).getDate()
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

function handleLogout() {
  auth.logout()
  router.push('/')
}

onMounted(async () => {
  try { appointments.value = (await getMyAppointments()).data } catch {} finally { loadingAppts.value = false }
})
</script>
