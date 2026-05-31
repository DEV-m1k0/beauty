<template>
  <div class="max-w-6xl mx-auto px-4 py-10">
    <h1 class="text-3xl font-bold mb-6">Управление услугами</h1>

    <div class="bg-white rounded-xl shadow-sm border p-6 mb-8">
      <h2 class="font-semibold mb-4">{{ editId ? 'Редактировать' : 'Добавить' }} услугу</h2>
      <form @submit.prevent="handleSubmit" class="grid grid-cols-1 sm:grid-cols-2 gap-3">
        <input v-model="form.name" required class="input" placeholder="Название" />
        <CustomSelect
          v-model="form.category_id"
          :options="categoryOptions"
          placeholder="Категория"
        />
        <input v-model.number="form.price" type="number" step="0.01" min="0" required class="input" placeholder="Цена" />
        <input v-model.number="form.duration_minutes" type="number" min="5" required class="input" placeholder="Длительность (мин)" />
        <input v-model="form.image_url" class="input sm:col-span-2" placeholder="Ссылка на изображение (URL)" />
        <textarea v-model="form.description" class="input sm:col-span-2" placeholder="Описание" rows="2"></textarea>
        <div v-if="form.image_url" class="sm:col-span-2">
          <p class="text-xs text-gray-400 mb-1">Превью:</p>
          <img :src="form.image_url" alt="Превью" class="h-32 w-48 object-cover rounded-lg border" @error="onImgError" />
        </div>
        <div class="sm:col-span-2 flex gap-3">
          <button type="submit" class="btn-primary">{{ editId ? 'Сохранить' : 'Добавить' }}</button>
          <button v-if="editId" type="button" @click="resetForm" class="btn-secondary">Отмена</button>
        </div>
      </form>
    </div>

    <Loader v-if="loading" />
    <div v-else class="overflow-x-auto">
      <table class="w-full text-sm">
        <thead class="bg-gray-50">
          <tr>
            <th class="text-left p-3">Фото</th>
            <th class="text-left p-3">Название</th>
            <th class="text-left p-3">Категория</th>
            <th class="text-right p-3">Цена</th>
            <th class="text-right p-3">Мин</th>
            <th class="text-center p-3">Активна</th>
            <th class="p-3"></th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="s in services" :key="s.id" class="border-t">
            <td class="p-3">
              <img v-if="s.image_url" :src="s.image_url" class="w-16 h-12 object-cover rounded" />
              <div v-else class="w-16 h-12 bg-gray-100 rounded flex items-center justify-center text-gray-300 text-xs">Нет</div>
            </td>
            <td class="p-3 font-medium">{{ s.name }}</td>
            <td class="p-3 text-gray-500">{{ s.category_name }}</td>
            <td class="p-3 text-right">{{ s.price }} ₽</td>
            <td class="p-3 text-right">{{ s.duration_minutes }}</td>
            <td class="p-3 text-center">
              <button @click="toggleActive(s)" class="text-xs font-medium px-2 py-0.5 rounded-full"
                :class="s.is_active ? 'bg-green-100 text-green-700 hover:bg-red-100 hover:text-red-700' : 'bg-red-100 text-red-700 hover:bg-green-100 hover:text-green-700'">
                {{ s.is_active ? 'Активна' : 'Неактивна' }}
              </button>
            </td>
            <td class="p-3 text-right space-x-2">
              <button @click="startEdit(s)" class="text-blue-500 hover:underline">Изм.</button>
              <button @click="handleDelete(s.id)" class="text-red-500 hover:underline">Уд.</button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted } from 'vue'
import { getServices, createService, updateService, deleteService } from '../../api/services'
import { getCategories } from '../../api/categories'
import { useToast } from '../../composables/useToast'
import Loader from '../../components/Loader.vue'
import CustomSelect from '../../components/CustomSelect.vue'

const toast = useToast()
const services = ref([])
const categories = ref([])
const loading = ref(true)
const editId = ref(null)
const form = reactive({ name: '', description: '', price: '', duration_minutes: '', category_id: '', image_url: '' })

const categoryOptions = computed(() =>
  categories.value.map(c => ({ value: c.id, label: c.name }))
)

function resetForm() {
  editId.value = null
  Object.assign(form, { name: '', description: '', price: '', duration_minutes: '', category_id: '', image_url: '' })
}

function startEdit(s) {
  editId.value = s.id
  Object.assign(form, {
    name: s.name, description: s.description || '', price: s.price,
    duration_minutes: s.duration_minutes, category_id: s.category_id,
    image_url: s.image_url || '',
  })
}

function onImgError(e) {
  e.target.style.display = 'none'
}

async function load() {
  loading.value = true
  try {
    const [sRes, cRes] = await Promise.all([getServices(), getCategories()])
    services.value = sRes.data
    categories.value = cRes.data
  } catch {} finally { loading.value = false }
}

async function toggleActive(s) {
  try {
    await updateService(s.id, { is_active: !s.is_active })
    toast.success(s.is_active ? 'Услуга деактивирована' : 'Услуга активирована')
    await load()
  } catch (e) { toast.error(e.response?.data?.detail || 'Ошибка') }
}

async function handleSubmit() {
  const data = {
    ...form,
    category_id: Number(form.category_id),
    price: Number(form.price),
    duration_minutes: Number(form.duration_minutes),
    image_url: form.image_url || null,
  }
  try {
    if (editId.value) {
      await updateService(editId.value, data)
      toast.success('Услуга обновлена')
    } else {
      await createService(data)
      toast.success('Услуга создана')
    }
    resetForm()
    await load()
  } catch (e) { toast.error(e.response?.data?.detail || 'Ошибка') }
}

async function handleDelete(id) {
  if (!confirm('Удалить услугу?')) return
  try { await deleteService(id); toast.success('Удалено'); await load() }
  catch (e) { toast.error(e.response?.data?.detail || 'Ошибка') }
}

onMounted(load)
</script>

<style scoped>
.input { @apply border border-gray-300 rounded-lg px-3 py-2 focus:ring-2 focus:ring-primary-300 focus:border-primary-300 outline-none; }
.btn-primary { @apply bg-primary-500 text-white px-5 py-2 rounded-lg hover:bg-primary-600 transition-colors text-sm; }
.btn-secondary { @apply bg-gray-200 text-gray-700 px-5 py-2 rounded-lg hover:bg-gray-300 transition-colors text-sm; }
</style>
