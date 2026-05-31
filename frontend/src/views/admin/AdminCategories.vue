<template>
  <div class="max-w-5xl mx-auto px-4 py-10">
    <h1 class="text-3xl font-bold mb-6">Управление категориями</h1>

    <div class="bg-white rounded-xl shadow-sm border p-6 mb-8">
      <h2 class="font-semibold mb-4">{{ editId ? 'Редактировать' : 'Добавить' }} категорию</h2>
      <form @submit.prevent="handleSubmit" class="flex flex-col sm:flex-row gap-3">
        <input v-model="form.name" required class="input flex-1" placeholder="Название" />
        <input v-model="form.description" class="input flex-1" placeholder="Описание" />
        <button type="submit" class="btn-primary whitespace-nowrap">{{ editId ? 'Сохранить' : 'Добавить' }}</button>
        <button v-if="editId" type="button" @click="resetForm" class="btn-secondary whitespace-nowrap">Отмена</button>
      </form>
    </div>

    <Loader v-if="loading" />
    <div v-else class="space-y-3">
      <div v-for="c in categories" :key="c.id" class="bg-white rounded-lg border p-4 flex justify-between items-center">
        <div>
          <p class="font-medium">{{ c.name }}</p>
          <p class="text-sm text-gray-400">{{ c.description || '—' }}</p>
        </div>
        <div class="flex gap-2">
          <button @click="startEdit(c)" class="text-blue-500 text-sm hover:underline">Изменить</button>
          <button @click="handleDelete(c.id)" class="text-red-500 text-sm hover:underline">Удалить</button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { getCategories, createCategory, updateCategory, deleteCategory } from '../../api/categories'
import { useToast } from '../../composables/useToast'
import Loader from '../../components/Loader.vue'

const toast = useToast()
const categories = ref([])
const loading = ref(true)
const editId = ref(null)
const form = reactive({ name: '', description: '' })

function resetForm() { editId.value = null; form.name = ''; form.description = '' }
function startEdit(c) { editId.value = c.id; form.name = c.name; form.description = c.description || '' }

async function load() {
  loading.value = true
  try { categories.value = (await getCategories()).data } catch {} finally { loading.value = false }
}

async function handleSubmit() {
  try {
    if (editId.value) {
      await updateCategory(editId.value, { name: form.name, description: form.description })
      toast.success('Категория обновлена')
    } else {
      await createCategory({ name: form.name, description: form.description })
      toast.success('Категория создана')
    }
    resetForm()
    await load()
  } catch (e) { toast.error(e.response?.data?.detail || 'Ошибка') }
}

async function handleDelete(id) {
  if (!confirm('Удалить категорию?')) return
  try { await deleteCategory(id); toast.success('Удалено'); await load() }
  catch (e) { toast.error(e.response?.data?.detail || 'Ошибка') }
}

onMounted(load)
</script>

<style scoped>
.input { @apply border border-gray-300 rounded-lg px-3 py-2 focus:ring-2 focus:ring-primary-300 focus:border-primary-300 outline-none; }
.btn-primary { @apply bg-primary-500 text-white px-5 py-2 rounded-lg hover:bg-primary-600 transition-colors text-sm; }
.btn-secondary { @apply bg-gray-200 text-gray-700 px-5 py-2 rounded-lg hover:bg-gray-300 transition-colors text-sm; }
</style>
