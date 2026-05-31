<template>
  <div class="max-w-6xl mx-auto px-4 py-10">
    <h1 class="text-3xl font-bold mb-6">Управление мастерами</h1>

    <div class="bg-white rounded-xl shadow-sm border p-6 mb-8">
      <h2 class="font-semibold mb-4">Добавить мастера</h2>
      <form @submit.prevent="handleCreate" class="grid grid-cols-1 sm:grid-cols-2 gap-3">
        <input v-model="form.full_name" required class="input" placeholder="Полное имя" />
        <input v-model="form.email" type="email" required class="input" placeholder="Email" />
        <input v-model="form.phone" class="input" placeholder="Телефон" />
        <input v-model="form.password" type="password" required class="input" placeholder="Пароль" minlength="6" />
        <input v-model="form.specialization" required class="input" placeholder="Специализация" />
        <input v-model.number="form.experience_years" type="number" min="0" class="input" placeholder="Опыт (лет)" />
        <input v-model="form.photo_url" class="input sm:col-span-2" placeholder="Ссылка на фото (URL)" />
        <textarea v-model="form.bio" class="input sm:col-span-2" placeholder="О мастере" rows="2"></textarea>
        <div class="sm:col-span-2">
          <button type="submit" class="btn-primary">Добавить</button>
        </div>
      </form>
    </div>

    <Loader v-if="loading" />
    <div v-else class="grid grid-cols-1 md:grid-cols-2 gap-4">
      <div v-for="m in masters" :key="m.id" class="bg-white rounded-lg border p-4">
        <p class="font-semibold">{{ m.full_name }}</p>
        <p class="text-sm text-primary-500">{{ m.specialization }}</p>
        <p class="text-xs text-gray-400">{{ m.email }} | Опыт: {{ m.experience_years }} лет</p>
        <p v-if="m.bio" class="text-sm text-gray-500 mt-1">{{ m.bio }}</p>

        <div class="mt-3 border-t pt-3">
          <p class="text-xs font-medium mb-2">Расписание:</p>
          <div v-if="schedules[m.id]?.length" class="text-xs text-gray-500 space-y-0.5">
            <p v-for="wh in schedules[m.id]" :key="wh.id">
              {{ weekdayName(wh.weekday) }}:
              <span v-if="wh.is_day_off" class="text-red-400">выходной</span>
              <span v-else>{{ wh.start_time?.slice(0,5) }} — {{ wh.end_time?.slice(0,5) }}</span>
            </p>
          </div>
          <p v-else class="text-xs text-gray-300">Не задано</p>

          <form @submit.prevent="addSchedule(m.id)" class="flex flex-wrap gap-2 mt-2">
            <CustomSelect
              v-model="whForm.weekday"
              :options="weekdayOptions"
              placeholder="День"
              size="sm"
              class="w-28"
            />
            <input v-model="whForm.start_time" type="time" class="input-sm" required />
            <input v-model="whForm.end_time" type="time" class="input-sm" required />
            <button type="submit" class="text-xs bg-primary-500 text-white px-3 py-1 rounded">+</button>
          </form>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted } from 'vue'
import { getMasters, createMaster, getMasterSchedule } from '../../api/masters'
import { createWorkingHour } from '../../api/workingHours'
import { useToast } from '../../composables/useToast'
import Loader from '../../components/Loader.vue'
import CustomSelect from '../../components/CustomSelect.vue'

const toast = useToast()
const masters = ref([])
const schedules = ref({})
const loading = ref(true)

const WEEKDAYS = ['Пн', 'Вт', 'Ср', 'Чт', 'Пт', 'Сб', 'Вс']
const weekdayOptions = computed(() => WEEKDAYS.map((name, i) => ({ value: i, label: name })))
function weekdayName(n) { return ['Понедельник','Вторник','Среда','Четверг','Пятница','Суббота','Воскресенье'][n] || n }

const form = reactive({
  full_name: '', email: '', phone: '', password: '',
  specialization: '', experience_years: 0, bio: '', photo_url: '',
})

const whForm = reactive({ weekday: '', start_time: '', end_time: '' })

async function load() {
  loading.value = true
  try {
    masters.value = (await getMasters()).data
    for (const m of masters.value) {
      try { schedules.value[m.id] = (await getMasterSchedule(m.id)).data } catch { schedules.value[m.id] = [] }
    }
  } catch {} finally { loading.value = false }
}

async function handleCreate() {
  try {
    await createMaster({ ...form, experience_years: Number(form.experience_years), photo_url: form.photo_url || null })
    toast.success('Мастер добавлен')
    Object.assign(form, { full_name: '', email: '', phone: '', password: '', specialization: '', experience_years: 0, bio: '', photo_url: '' })
    await load()
  } catch (e) { toast.error(e.response?.data?.detail || 'Ошибка') }
}

async function addSchedule(masterId) {
  try {
    await createWorkingHour({
      master_id: masterId,
      weekday: Number(whForm.weekday),
      start_time: whForm.start_time + ':00',
      end_time: whForm.end_time + ':00',
      is_day_off: false,
    })
    toast.success('Расписание добавлено')
    whForm.weekday = ''; whForm.start_time = ''; whForm.end_time = ''
    schedules.value[masterId] = (await getMasterSchedule(masterId)).data
  } catch (e) { toast.error(e.response?.data?.detail || 'Ошибка') }
}

onMounted(load)
</script>

<style scoped>
.input { @apply border border-gray-300 rounded-lg px-3 py-2 focus:ring-2 focus:ring-primary-300 focus:border-primary-300 outline-none text-sm; }
.input-sm { @apply border border-gray-300 rounded px-2 py-1 text-xs focus:ring-1 focus:ring-primary-300 outline-none; }
.btn-primary { @apply bg-primary-500 text-white px-5 py-2 rounded-lg hover:bg-primary-600 transition-colors text-sm; }
</style>
