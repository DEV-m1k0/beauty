<template>
  <div>
    <section class="relative h-72 md:h-80 overflow-hidden">
      <img
        src="https://images.unsplash.com/photo-1521590832167-7bcbfaa6381f?w=1920&q=80"
        alt="Записаться"
        class="absolute inset-0 w-full h-full object-cover"
      />
      <div class="absolute inset-0 bg-gradient-to-t from-black/70 via-black/40 to-black/20"></div>
      <div class="absolute inset-0 flex flex-col justify-end p-8 md:p-16 lg:p-20">
        <p class="font-body text-xs font-semibold tracking-widest uppercase text-primary-300 mb-3">Онлайн-запись</p>
        <h1 class="font-heading text-4xl md:text-5xl font-bold text-white drop-shadow-lg">Записаться на приём</h1>
      </div>
    </section>

    <div class="max-w-6xl mx-auto px-6 lg:px-10 py-16">
      <div class="grid grid-cols-1 lg:grid-cols-5 gap-12 lg:gap-16">

        <div class="lg:col-span-3">
          <Loader v-if="loading" />
          <form v-else @submit.prevent="handleSubmit" class="space-y-8">

            <div>
              <div class="flex items-center gap-3 mb-4">
                <span class="w-8 h-8 border border-gray-300 text-gray-500 font-body text-xs font-bold flex items-center justify-center">1</span>
                <h2 class="font-body text-sm font-semibold tracking-wider uppercase text-gray-900">Выберите услугу</h2>
              </div>
              <CustomSelect
                v-model="form.service_id"
                :options="serviceOptions"
                placeholder="Выберите услугу"
                @update:model-value="onServiceChange"
              />
              <div v-if="selectedService" class="mt-4 bg-gray-50 p-4 flex justify-between items-center">
                <div>
                  <p class="font-body text-sm font-medium text-gray-900">{{ selectedService.name }}</p>
                  <p class="font-body text-xs text-gray-400">{{ selectedService.duration_minutes }} мин</p>
                </div>
                <span class="font-body text-lg font-bold text-primary-600">{{ selectedService.price }} ₽</span>
              </div>
            </div>

            <div>
              <div class="flex items-center gap-3 mb-4">
                <span class="w-8 h-8 border border-gray-300 text-gray-500 font-body text-xs font-bold flex items-center justify-center">2</span>
                <h2 class="font-body text-sm font-semibold tracking-wider uppercase text-gray-900">Выберите мастера</h2>
              </div>
              <CustomSelect
                v-model="form.master_id"
                :options="masterOptions"
                placeholder="Выберите мастера"
                @update:model-value="loadSchedule"
              />
              <div v-if="schedule.length" class="mt-4 bg-gray-50 p-4">
                <p class="font-body text-xs font-semibold tracking-wider uppercase text-gray-400 mb-3">Расписание мастера</p>
                <div class="grid grid-cols-2 sm:grid-cols-3 gap-2">
                  <div
                    v-for="wh in schedule" :key="wh.id"
                    class="px-3 py-2 font-body text-xs"
                    :class="wh.is_day_off ? 'bg-red-50 text-red-400' : 'bg-white border border-gray-200 text-gray-600'"
                  >
                    <span class="font-semibold">{{ weekdayShort(wh.weekday) }}</span>
                    <span v-if="!wh.is_day_off"> {{ wh.start_time?.slice(0,5) }}–{{ wh.end_time?.slice(0,5) }}</span>
                    <span v-else> выходной</span>
                  </div>
                </div>
              </div>
            </div>

            <div>
              <div class="flex items-center gap-3 mb-4">
                <span class="w-8 h-8 border border-gray-300 text-gray-500 font-body text-xs font-bold flex items-center justify-center">3</span>
                <h2 class="font-body text-sm font-semibold tracking-wider uppercase text-gray-900">Дата и время</h2>
              </div>
              <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
                <div>
                  <label class="font-body text-xs text-gray-400 mb-1.5 block">Дата</label>
                  <input v-model="form.appointment_date" type="date" required class="input" :min="minDate" />
                </div>
                <div>
                  <label class="font-body text-xs text-gray-400 mb-1.5 block">Время начала</label>
                  <input v-model="form.start_time" type="time" required class="input" step="1800" />
                </div>
              </div>
            </div>

            <div>
              <div class="flex items-center gap-3 mb-4">
                <span class="w-8 h-8 border border-gray-300 text-gray-500 font-body text-xs font-bold flex items-center justify-center">4</span>
                <h2 class="font-body text-sm font-semibold tracking-wider uppercase text-gray-900">Дополнительно</h2>
              </div>
              <textarea
                v-model="form.comment"
                rows="3"
                class="input"
                placeholder="Пожелания или комментарий..."
              ></textarea>
            </div>

            <p v-if="error" class="font-body text-sm text-red-500">{{ error }}</p>

            <button
              type="submit"
              :disabled="submitting"
              class="w-full font-body text-xs font-semibold tracking-widest uppercase bg-gray-900 text-white px-6 py-4 hover:bg-gray-800 transition-all duration-300 disabled:opacity-50"
            >
              {{ submitting ? 'Оформление...' : 'Записаться' }}
            </button>
          </form>
        </div>

        <div class="lg:col-span-2 lg:sticky lg:top-28 lg:self-start space-y-6">
          <div class="bg-white border border-gray-100 p-8">
            <h3 class="font-body text-xs font-semibold tracking-widest uppercase text-gray-400 mb-6">Ваша запись</h3>

            <div class="space-y-4">
              <div class="flex justify-between items-center">
                <span class="font-body text-sm text-gray-400">Услуга</span>
                <span class="font-body text-sm font-medium text-gray-900 text-right max-w-[60%] truncate">
                  {{ selectedService?.name || '—' }}
                </span>
              </div>
              <div class="h-px bg-gray-50"></div>
              <div class="flex justify-between items-center">
                <span class="font-body text-sm text-gray-400">Мастер</span>
                <span class="font-body text-sm font-medium text-gray-900 text-right max-w-[60%] truncate">
                  {{ selectedMaster?.full_name || '—' }}
                </span>
              </div>
              <div class="h-px bg-gray-50"></div>
              <div class="flex justify-between items-center">
                <span class="font-body text-sm text-gray-400">Дата</span>
                <span class="font-body text-sm font-medium text-gray-900">
                  {{ form.appointment_date ? formatDate(form.appointment_date) : '—' }}
                </span>
              </div>
              <div class="h-px bg-gray-50"></div>
              <div class="flex justify-between items-center">
                <span class="font-body text-sm text-gray-400">Время</span>
                <span class="font-body text-sm font-medium text-gray-900">
                  {{ form.start_time || '—' }}
                </span>
              </div>
              <div class="h-px bg-gray-50"></div>
              <div class="flex justify-between items-center">
                <span class="font-body text-sm text-gray-400">Длительность</span>
                <span class="font-body text-sm font-medium text-gray-900">
                  {{ selectedService ? selectedService.duration_minutes + ' мин' : '—' }}
                </span>
              </div>
            </div>

            <div v-if="selectedService" class="mt-6 pt-6 border-t border-gray-100 flex justify-between items-center">
              <span class="font-body text-sm font-semibold text-gray-900">Итого</span>
              <span class="font-body text-2xl font-bold text-primary-600">{{ selectedService.price }} ₽</span>
            </div>
          </div>

          <div class="bg-primary-50 p-6">
            <div class="flex gap-3">
              <svg class="w-5 h-5 text-primary-500 shrink-0 mt-0.5" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" d="m11.25 11.25.041-.02a.75.75 0 0 1 1.063.852l-.708 2.836a.75.75 0 0 0 1.063.853l.041-.021M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0Zm-9-3.75h.008v.008H12V8.25Z" />
              </svg>
              <div>
                <p class="font-body text-sm font-medium text-gray-900 mb-1">Бесплатная отмена</p>
                <p class="font-body text-xs text-gray-500 leading-relaxed">Вы можете отменить запись в любой момент из личного кабинета.</p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { getServices } from '../api/services'
import { getMasters, getMasterSchedule } from '../api/masters'
import { createAppointment } from '../api/appointments'
import { useToast } from '../composables/useToast'
import Loader from '../components/Loader.vue'
import CustomSelect from '../components/CustomSelect.vue'

const router = useRouter()
const toast = useToast()

const services = ref([])
const masters = ref([])
const schedule = ref([])
const loading = ref(true)
const submitting = ref(false)
const error = ref('')

const form = reactive({
  service_id: '',
  master_id: '',
  appointment_date: '',
  start_time: '',
  comment: '',
})

const minDate = computed(() => new Date().toISOString().split('T')[0])

const serviceOptions = computed(() =>
  services.value.map(s => ({ value: s.id, label: `${s.name} — ${s.price} ₽ (${s.duration_minutes} мин)` }))
)

const masterOptions = computed(() =>
  masters.value.map(m => ({ value: m.id, label: `${m.full_name} — ${m.specialization}` }))
)

const selectedService = computed(() =>
  services.value.find(s => s.id == form.service_id) || null
)

const selectedMaster = computed(() =>
  masters.value.find(m => m.id == form.master_id) || null
)

const WEEKDAYS_SHORT = ['Пн', 'Вт', 'Ср', 'Чт', 'Пт', 'Сб', 'Вс']
function weekdayShort(n) { return WEEKDAYS_SHORT[n] || n }

function formatDate(d) {
  return new Date(d).toLocaleDateString('ru-RU', { day: 'numeric', month: 'long', year: 'numeric' })
}

function onServiceChange() {}

async function loadSchedule() {
  if (!form.master_id) { schedule.value = []; return }
  try { schedule.value = (await getMasterSchedule(form.master_id)).data } catch { schedule.value = [] }
}

async function handleSubmit() {
  error.value = ''
  submitting.value = true
  try {
    await createAppointment({
      service_id: Number(form.service_id),
      master_id: Number(form.master_id),
      appointment_date: form.appointment_date,
      start_time: form.start_time + ':00',
      comment: form.comment || null,
    })
    toast.success('Запись создана!')
    router.push('/my-appointments')
  } catch (e) {
    error.value = e.response?.data?.detail || 'Ошибка создания записи'
  } finally { submitting.value = false }
}

onMounted(async () => {
  try {
    const [sRes, mRes] = await Promise.all([getServices(), getMasters()])
    services.value = sRes.data
    masters.value = mRes.data
  } catch {} finally { loading.value = false }
})
</script>

<style scoped>
.input {
  @apply w-full border border-gray-200 px-4 py-3 font-body text-sm text-gray-700 outline-none
         focus:border-gray-900 transition-colors;
}
</style>
