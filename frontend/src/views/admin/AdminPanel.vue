<template>
  <div>
    <section class="relative h-72 md:h-80 overflow-hidden">
      <img src="https://images.unsplash.com/photo-1560066984-138dadb4c035?w=1920&q=80" alt="Админ-панель" class="absolute inset-0 w-full h-full object-cover" />
      <div class="absolute inset-0 bg-gradient-to-t from-black/70 via-black/40 to-black/20"></div>
      <div class="absolute inset-0 flex flex-col justify-end p-8 md:p-16 lg:p-20">
        <p class="font-body text-xs font-semibold tracking-widest uppercase text-primary-300 mb-3">Управление</p>
        <h1 class="font-heading text-4xl md:text-5xl font-bold text-white drop-shadow-lg">Панель администратора</h1>
      </div>
    </section>

    <div class="max-w-7xl mx-auto px-6 lg:px-10 py-16">
      <div class="flex flex-wrap gap-2 mb-12 border-b border-gray-200 pb-4">
        <button
          v-for="tab in tabs" :key="tab.id"
          @click="activeTab = tab.id"
          class="font-body text-xs font-semibold tracking-widest uppercase px-5 py-2.5 transition-all duration-300"
          :class="activeTab === tab.id
            ? 'bg-gray-900 text-white'
            : 'text-gray-500 hover:text-gray-900'"
        >
          {{ tab.label }}
        </button>
      </div>

      <section v-if="activeTab === 'appointments'">
        <Loader v-if="loadingAppts" />
        <div v-else class="overflow-x-auto">
          <table class="w-full font-body text-sm">
            <thead>
              <tr class="border-b border-gray-200">
                <th class="text-left py-3 px-3 font-semibold text-xs tracking-wider uppercase text-gray-400">#</th>
                <th class="text-left py-3 px-3 font-semibold text-xs tracking-wider uppercase text-gray-400">Клиент</th>
                <th class="text-left py-3 px-3 font-semibold text-xs tracking-wider uppercase text-gray-400">Мастер</th>
                <th class="text-left py-3 px-3 font-semibold text-xs tracking-wider uppercase text-gray-400">Услуга</th>
                <th class="text-left py-3 px-3 font-semibold text-xs tracking-wider uppercase text-gray-400">Дата / Время</th>
                <th class="text-center py-3 px-3 font-semibold text-xs tracking-wider uppercase text-gray-400">Статус</th>
                <th class="py-3 px-3"></th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="a in appointments" :key="a.id" class="border-b border-gray-50 hover:bg-gray-50/50 transition-colors">
                <td class="py-3 px-3 text-gray-400">{{ a.id }}</td>
                <td class="py-3 px-3 font-medium text-gray-900">{{ a.client_name }}</td>
                <td class="py-3 px-3 text-gray-600">{{ a.master_name }}</td>
                <td class="py-3 px-3 text-gray-600">{{ a.service_name }}</td>
                <td class="py-3 px-3 text-gray-600">{{ a.appointment_date }} · {{ a.start_time?.slice(0,5) }}–{{ a.end_time?.slice(0,5) }}</td>
                <td class="py-3 px-3 text-center">
                  <span class="font-body text-[10px] font-semibold tracking-widest uppercase px-2.5 py-1" :class="statusClass(a.status)">
                    {{ statusLabel(a.status) }}
                  </span>
                </td>
                <td class="py-3 px-3 text-right">
                  <div v-if="a.status !== 'cancelled' && a.status !== 'completed'" class="flex gap-1 justify-end">
                    <button @click="changeStatus(a.id, 'approved')" class="act-btn border-green-300 text-green-600 hover:bg-green-500 hover:text-white">Подтв.</button>
                    <button @click="changeStatus(a.id, 'completed')" class="act-btn border-gray-300 text-gray-600 hover:bg-gray-900 hover:text-white">Заверш.</button>
                    <button @click="changeStatus(a.id, 'cancelled')" class="act-btn border-red-300 text-red-500 hover:bg-red-500 hover:text-white">Отмена</button>
                  </div>
                </td>
              </tr>
            </tbody>
          </table>
          <p v-if="!appointments.length" class="font-body text-gray-300 text-center py-12">Записей нет</p>
        </div>
      </section>

      <section v-if="activeTab === 'services'">
        <div class="bg-white border border-gray-100 p-6 mb-8">
          <h3 class="font-body text-xs font-semibold tracking-widest uppercase text-gray-400 mb-4">
            {{ svcEditId ? 'Редактировать услугу' : 'Новая услуга' }}
          </h3>
          <form @submit.prevent="submitService" class="grid grid-cols-1 sm:grid-cols-2 gap-3">
            <input v-model="svcForm.name" required class="input" placeholder="Название" />
            <CustomSelect v-model="svcForm.category_id" :options="categoryOptions" placeholder="Категория" />
            <input v-model.number="svcForm.price" type="number" step="0.01" min="0" required class="input" placeholder="Цена" />
            <input v-model.number="svcForm.duration_minutes" type="number" min="5" required class="input" placeholder="Длительность (мин)" />
            <input v-model="svcForm.image_url" class="input sm:col-span-2" placeholder="Ссылка на изображение (URL)" />
            <textarea v-model="svcForm.description" class="input sm:col-span-2" placeholder="Описание" rows="2"></textarea>
            <div v-if="svcForm.image_url" class="sm:col-span-2">
              <img :src="svcForm.image_url" alt="" class="h-24 w-36 object-cover border" @error="e => e.target.style.display='none'" />
            </div>
            <div class="sm:col-span-2 flex gap-3">
              <button type="submit" class="btn-dark">{{ svcEditId ? 'Сохранить' : 'Добавить' }}</button>
              <button v-if="svcEditId" type="button" @click="resetSvcForm" class="btn-light">Отмена</button>
            </div>
          </form>
        </div>
        <div class="overflow-x-auto">
          <table class="w-full font-body text-sm">
            <thead>
              <tr class="border-b border-gray-200">
                <th class="text-left py-3 px-3 th-style">Фото</th>
                <th class="text-left py-3 px-3 th-style">Название</th>
                <th class="text-left py-3 px-3 th-style">Категория</th>
                <th class="text-right py-3 px-3 th-style">Цена</th>
                <th class="text-center py-3 px-3 th-style">Статус</th>
                <th class="py-3 px-3"></th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="s in services" :key="s.id" class="border-b border-gray-50 hover:bg-gray-50/50 transition-colors">
                <td class="py-3 px-3">
                  <img v-if="s.image_url" :src="s.image_url" class="w-14 h-10 object-cover" />
                  <div v-else class="w-14 h-10 bg-gray-100 flex items-center justify-center text-gray-300 text-[10px]">—</div>
                </td>
                <td class="py-3 px-3 font-medium text-gray-900">{{ s.name }}</td>
                <td class="py-3 px-3 text-gray-500">{{ s.category_name }}</td>
                <td class="py-3 px-3 text-right text-gray-900 font-medium">{{ s.price }} ₽</td>
                <td class="py-3 px-3 text-center">
                  <button @click="toggleSvcActive(s)" class="text-[10px] font-semibold tracking-wider uppercase px-2.5 py-1"
                    :class="s.is_active ? 'bg-green-50 text-green-600 border border-green-200' : 'bg-red-50 text-red-400 border border-red-200'">
                    {{ s.is_active ? 'Активна' : 'Неактивна' }}
                  </button>
                </td>
                <td class="py-3 px-3 text-right space-x-2">
                  <button @click="startSvcEdit(s)" class="link-btn text-gray-500">Изм.</button>
                  <button @click="deleteSvc(s.id)" class="link-btn text-red-400">Уд.</button>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </section>

      <section v-if="activeTab === 'categories'">
        <div class="bg-white border border-gray-100 p-6 mb-8">
          <h3 class="font-body text-xs font-semibold tracking-widest uppercase text-gray-400 mb-4">
            {{ catEditId ? 'Редактировать категорию' : 'Новая категория' }}
          </h3>
          <form @submit.prevent="submitCategory" class="flex flex-col sm:flex-row gap-3">
            <input v-model="catForm.name" required class="input flex-1" placeholder="Название" />
            <input v-model="catForm.description" class="input flex-1" placeholder="Описание" />
            <button type="submit" class="btn-dark whitespace-nowrap">{{ catEditId ? 'Сохранить' : 'Добавить' }}</button>
            <button v-if="catEditId" type="button" @click="resetCatForm" class="btn-light whitespace-nowrap">Отмена</button>
          </form>
        </div>
        <div class="space-y-2">
          <div v-for="c in categories" :key="c.id" class="flex justify-between items-center py-4 border-b border-gray-50">
            <div>
              <p class="font-body text-sm font-medium text-gray-900">{{ c.name }}</p>
              <p class="font-body text-xs text-gray-400">{{ c.description || '—' }}</p>
            </div>
            <div class="flex gap-3">
              <button @click="startCatEdit(c)" class="link-btn text-gray-500">Изменить</button>
              <button @click="deleteCat(c.id)" class="link-btn text-red-400">Удалить</button>
            </div>
          </div>
        </div>
      </section>

      <section v-if="activeTab === 'masters'">
        <div class="bg-white border border-gray-100 p-6 mb-8">
          <h3 class="font-body text-xs font-semibold tracking-widest uppercase text-gray-400 mb-4">Добавить мастера</h3>
          <form @submit.prevent="submitMaster" class="grid grid-cols-1 sm:grid-cols-2 gap-3">
            <input v-model="masterForm.full_name" required class="input" placeholder="Полное имя" />
            <input v-model="masterForm.email" type="email" required class="input" placeholder="Email" />
            <input v-model="masterForm.phone" class="input" placeholder="Телефон" />
            <input v-model="masterForm.password" type="password" required class="input" placeholder="Пароль" minlength="6" />
            <input v-model="masterForm.specialization" required class="input" placeholder="Специализация" />
            <input v-model.number="masterForm.experience_years" type="number" min="0" class="input" placeholder="Опыт (лет)" />
            <input v-model="masterForm.photo_url" class="input sm:col-span-2" placeholder="Ссылка на фото (URL)" />
            <textarea v-model="masterForm.bio" class="input sm:col-span-2" placeholder="О мастере" rows="2"></textarea>
            <div class="sm:col-span-2"><button type="submit" class="btn-dark">Добавить</button></div>
          </form>
        </div>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
          <div v-for="m in masters" :key="m.id" class="bg-white border border-gray-100 p-5">
            <div class="flex items-center gap-4 mb-3">
              <div class="w-12 h-12 rounded-full bg-primary-50 flex items-center justify-center shrink-0">
                <img v-if="m.photo_url" :src="m.photo_url" class="w-12 h-12 rounded-full object-cover" />
                <span v-else class="font-body text-sm font-bold text-primary-500">{{ m.full_name?.split(' ').map(w=>w[0]).join('').slice(0,2) }}</span>
              </div>
              <div>
                <p class="font-body text-sm font-semibold text-gray-900">{{ m.full_name }}</p>
                <p class="font-body text-xs text-primary-500">{{ m.specialization }}</p>
              </div>
            </div>
            <p class="font-body text-xs text-gray-400 mb-3">{{ m.email }} · Опыт: {{ m.experience_years }} лет</p>
            <div class="border-t border-gray-50 pt-3 mt-3">
              <p class="font-body text-[10px] tracking-widest uppercase text-gray-400 font-semibold mb-2">Расписание</p>
              <div v-if="schedules[m.id]?.length" class="flex flex-wrap gap-1.5 mb-3">
                <span v-for="wh in schedules[m.id]" :key="wh.id"
                  class="font-body text-[10px] px-2 py-1"
                  :class="wh.is_day_off ? 'bg-red-50 text-red-400' : 'bg-gray-50 text-gray-600'">
                  {{ WEEKDAYS[wh.weekday] }} <template v-if="!wh.is_day_off">{{ wh.start_time?.slice(0,5) }}–{{ wh.end_time?.slice(0,5) }}</template>
                </span>
              </div>
              <p v-else class="font-body text-xs text-gray-300 mb-3">Не задано</p>
              <form @submit.prevent="addSchedule(m.id)" class="flex flex-wrap gap-2">
                <CustomSelect v-model="whForm.weekday" :options="weekdayOptions" placeholder="День" size="sm" class="w-24" />
                <input v-model="whForm.start_time" type="time" class="input-sm w-24" required />
                <input v-model="whForm.end_time" type="time" class="input-sm w-24" required />
                <button type="submit" class="font-body text-[10px] font-semibold uppercase bg-gray-900 text-white px-3 py-1 hover:bg-gray-800 transition-colors">+</button>
              </form>
            </div>
          </div>
        </div>
      </section>

      <section v-if="activeTab === 'reviews'">
        <Loader v-if="loadingReviews" />
        <div v-else class="space-y-0">
          <div v-for="(r, idx) in reviews" :key="r.id"
            class="flex items-start justify-between py-5 gap-4"
            :class="idx < reviews.length - 1 ? 'border-b border-gray-50' : ''">
            <div class="flex items-start gap-4 min-w-0">
              <div class="w-10 h-10 rounded-full bg-primary-50 flex items-center justify-center shrink-0">
                <span class="font-body text-xs font-bold text-primary-500">{{ r.client_name?.split(' ').map(w=>w[0]).join('').slice(0,2) }}</span>
              </div>
              <div class="min-w-0">
                <div class="flex items-center gap-3 mb-1">
                  <p class="font-body text-sm font-semibold text-gray-900">{{ r.client_name }}</p>
                  <div class="flex gap-0.5">
                    <span v-for="i in 5" :key="i" class="text-xs" :class="i <= r.rating ? 'text-yellow-400' : 'text-gray-200'">&#9733;</span>
                  </div>
                </div>
                <p class="font-body text-xs text-gray-400 mb-1.5">о мастере {{ r.master_name }} · {{ r.created_at ? new Date(r.created_at).toLocaleDateString('ru-RU') : '' }}</p>
                <p class="font-body text-sm text-gray-600">{{ r.text || 'Без комментария' }}</p>
              </div>
            </div>
            <button @click="handleDeleteReview(r.id)" class="link-btn text-red-400 shrink-0">Удалить</button>
          </div>
          <p v-if="!reviews.length" class="font-body text-gray-300 text-center py-12">Отзывов нет</p>
        </div>
      </section>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted } from 'vue'
import { getServices, createService, updateService, deleteService } from '../../api/services'
import { getCategories, createCategory, updateCategory, deleteCategory } from '../../api/categories'
import { getMasters, createMaster, getMasterSchedule } from '../../api/masters'
import { getAllAppointments, updateAppointmentStatus } from '../../api/appointments'
import { getReviews, deleteReview } from '../../api/reviews'
import { createWorkingHour } from '../../api/workingHours'
import { useToast } from '../../composables/useToast'
import Loader from '../../components/Loader.vue'
import CustomSelect from '../../components/CustomSelect.vue'

const toast = useToast()
const activeTab = ref('appointments')

const tabs = [
  { id: 'appointments', label: 'Записи' },
  { id: 'services', label: 'Услуги' },
  { id: 'categories', label: 'Категории' },
  { id: 'masters', label: 'Мастера' },
  { id: 'reviews', label: 'Отзывы' },
]

const appointments = ref([])
const services = ref([])
const categories = ref([])
const masters = ref([])
const reviews = ref([])
const schedules = ref({})
const loadingAppts = ref(true)
const loadingReviews = ref(true)

const WEEKDAYS = ['Пн', 'Вт', 'Ср', 'Чт', 'Пт', 'Сб', 'Вс']
const weekdayOptions = computed(() => WEEKDAYS.map((name, i) => ({ value: i, label: name })))
const categoryOptions = computed(() => categories.value.map(c => ({ value: c.id, label: c.name })))

function statusLabel(s) { return { created: 'Ожидает', approved: 'Подтверждена', cancelled: 'Отменена', completed: 'Завершена' }[s] || s }
function statusClass(s) {
  return { created: 'bg-blue-50 text-blue-600 border border-blue-200', approved: 'bg-green-50 text-green-600 border border-green-200', cancelled: 'bg-red-50 text-red-400 border border-red-200', completed: 'bg-gray-50 text-gray-500 border border-gray-200' }[s] || 'bg-gray-50 text-gray-500'
}
async function loadAppointments() { loadingAppts.value = true; try { appointments.value = (await getAllAppointments()).data } catch {} finally { loadingAppts.value = false } }
async function changeStatus(id, status) { try { await updateAppointmentStatus(id, { status }); toast.success('Статус обновлён'); await loadAppointments() } catch (e) { toast.error(e.response?.data?.detail || 'Ошибка') } }

const svcEditId = ref(null)
const svcForm = reactive({ name: '', description: '', price: '', duration_minutes: '', category_id: '', image_url: '' })
function resetSvcForm() { svcEditId.value = null; Object.assign(svcForm, { name: '', description: '', price: '', duration_minutes: '', category_id: '', image_url: '' }) }
function startSvcEdit(s) { svcEditId.value = s.id; Object.assign(svcForm, { name: s.name, description: s.description || '', price: s.price, duration_minutes: s.duration_minutes, category_id: s.category_id, image_url: s.image_url || '' }) }
async function loadServices() { const [sRes, cRes] = await Promise.all([getServices(), getCategories()]); services.value = sRes.data; categories.value = cRes.data }
async function toggleSvcActive(s) { try { await updateService(s.id, { is_active: !s.is_active }); toast.success(s.is_active ? 'Деактивирована' : 'Активирована'); await loadServices() } catch (e) { toast.error(e.response?.data?.detail || 'Ошибка') } }
async function submitService() {
  const data = { ...svcForm, category_id: Number(svcForm.category_id), price: Number(svcForm.price), duration_minutes: Number(svcForm.duration_minutes), image_url: svcForm.image_url || null }
  try { if (svcEditId.value) { await updateService(svcEditId.value, data); toast.success('Обновлено') } else { await createService(data); toast.success('Создано') }; resetSvcForm(); await loadServices() } catch (e) { toast.error(e.response?.data?.detail || 'Ошибка') }
}
async function deleteSvc(id) { if (!confirm('Удалить услугу?')) return; try { await deleteService(id); toast.success('Удалено'); await loadServices() } catch (e) { toast.error(e.response?.data?.detail || 'Ошибка') } }

const catEditId = ref(null)
const catForm = reactive({ name: '', description: '' })
function resetCatForm() { catEditId.value = null; catForm.name = ''; catForm.description = '' }
function startCatEdit(c) { catEditId.value = c.id; catForm.name = c.name; catForm.description = c.description || '' }
async function submitCategory() {
  try { if (catEditId.value) { await updateCategory(catEditId.value, { name: catForm.name, description: catForm.description }); toast.success('Обновлено') } else { await createCategory({ name: catForm.name, description: catForm.description }); toast.success('Создано') }; resetCatForm(); await loadServices() } catch (e) { toast.error(e.response?.data?.detail || 'Ошибка') }
}
async function deleteCat(id) { if (!confirm('Удалить категорию?')) return; try { await deleteCategory(id); toast.success('Удалено'); await loadServices() } catch (e) { toast.error(e.response?.data?.detail || 'Ошибка') } }

const masterForm = reactive({ full_name: '', email: '', phone: '', password: '', specialization: '', experience_years: 0, bio: '', photo_url: '' })
const whForm = reactive({ weekday: '', start_time: '', end_time: '' })
async function loadMasters() {
  masters.value = (await getMasters()).data
  for (const m of masters.value) { try { schedules.value[m.id] = (await getMasterSchedule(m.id)).data } catch { schedules.value[m.id] = [] } }
}
async function submitMaster() {
  try { await createMaster({ ...masterForm, experience_years: Number(masterForm.experience_years), photo_url: masterForm.photo_url || null }); toast.success('Мастер добавлен'); Object.assign(masterForm, { full_name: '', email: '', phone: '', password: '', specialization: '', experience_years: 0, bio: '', photo_url: '' }); await loadMasters() } catch (e) { toast.error(e.response?.data?.detail || 'Ошибка') }
}
async function addSchedule(masterId) {
  try { await createWorkingHour({ master_id: masterId, weekday: Number(whForm.weekday), start_time: whForm.start_time + ':00', end_time: whForm.end_time + ':00', is_day_off: false }); toast.success('Добавлено'); whForm.weekday = ''; whForm.start_time = ''; whForm.end_time = ''; schedules.value[masterId] = (await getMasterSchedule(masterId)).data } catch (e) { toast.error(e.response?.data?.detail || 'Ошибка') }
}

async function loadReviews() { loadingReviews.value = true; try { reviews.value = (await getReviews()).data } catch {} finally { loadingReviews.value = false } }
async function handleDeleteReview(id) { if (!confirm('Удалить отзыв?')) return; try { await deleteReview(id); toast.success('Отзыв удалён'); await loadReviews() } catch (e) { toast.error(e.response?.data?.detail || 'Ошибка') } }

onMounted(async () => {
  await Promise.all([loadAppointments(), loadServices(), loadMasters(), loadReviews()])
})
</script>

<style scoped>
.input { @apply w-full border border-gray-200 px-4 py-3 font-body text-sm text-gray-700 outline-none focus:border-gray-900 transition-colors; }
.input-sm { @apply border border-gray-200 px-2 py-1.5 font-body text-xs text-gray-700 outline-none focus:border-gray-900 transition-colors; }
.btn-dark { @apply font-body text-xs font-semibold tracking-widest uppercase bg-gray-900 text-white px-6 py-3 hover:bg-gray-800 transition-colors; }
.btn-light { @apply font-body text-xs font-semibold tracking-widest uppercase bg-gray-100 text-gray-600 px-6 py-3 hover:bg-gray-200 transition-colors; }
.act-btn { @apply text-[10px] font-body font-semibold tracking-wide uppercase px-2 py-1 border transition-colors; }
.link-btn { @apply font-body text-xs font-medium border-b pb-0.5 hover:opacity-70 transition-opacity; }
.th-style { @apply font-semibold text-xs tracking-wider uppercase text-gray-400; }
</style>
