<template>
  <div>
    <section class="relative h-72 md:h-80 overflow-hidden">
      <img
        src="https://images.unsplash.com/photo-1522337360788-8b13dee7a37e?w=1920&q=80"
        alt="Отзывы"
        class="absolute inset-0 w-full h-full object-cover"
      />
      <div class="absolute inset-0 bg-gradient-to-t from-black/70 via-black/40 to-black/20"></div>
      <div class="absolute inset-0 flex flex-col justify-end p-8 md:p-16 lg:p-20">
        <p class="font-body text-xs font-semibold tracking-widest uppercase text-primary-300 mb-3">Мнения наших клиентов</p>
        <h1 class="font-heading text-4xl md:text-5xl font-bold text-white drop-shadow-lg">Отзывы</h1>
      </div>
    </section>

    <div class="max-w-7xl mx-auto px-6 lg:px-10 py-20">
      <div class="grid grid-cols-1 lg:grid-cols-3 gap-16">

        <div class="lg:col-span-2">
          <div v-if="reviews.length" class="flex items-center gap-6 mb-12 pb-12 border-b border-gray-100">
            <div class="text-center">
              <p class="font-body text-5xl font-bold text-gray-900">{{ avgRating }}</p>
              <div class="flex justify-center mt-1 mb-1">
                <span v-for="i in 5" :key="i" class="text-lg" :class="i <= Math.round(avgRatingNum) ? 'text-yellow-400' : 'text-gray-200'">&#9733;</span>
              </div>
              <p class="font-body text-xs text-gray-400">средняя оценка</p>
            </div>
            <div class="h-16 w-px bg-gray-200"></div>
            <div class="text-center">
              <p class="font-body text-5xl font-bold text-gray-900">{{ reviews.length }}</p>
              <p class="font-body text-xs text-gray-400 mt-2">отзывов</p>
            </div>
          </div>

          <Loader v-if="loading" />

          <div v-else-if="reviews.length" class="space-y-8">
            <div v-for="r in reviews" :key="r.id" class="pb-8 border-b border-gray-100 last:border-0">
              <div class="flex items-start justify-between mb-3">
                <div class="flex items-center gap-4">
                  <div class="w-12 h-12 rounded-full bg-primary-50 flex items-center justify-center shrink-0">
                    <span class="font-body text-sm font-bold text-primary-500">{{ getInitials(r.client_name) }}</span>
                  </div>
                  <div>
                    <p class="font-body text-sm font-semibold text-gray-900">{{ r.client_name }}</p>
                    <p class="font-body text-xs text-gray-400">о мастере {{ r.master_name }}</p>
                  </div>
                </div>
                <p v-if="r.created_at" class="font-body text-xs text-gray-300 whitespace-nowrap">
                  {{ formatDate(r.created_at) }}
                </p>
              </div>
              <div class="flex gap-0.5 mb-3">
                <span v-for="i in 5" :key="i" class="text-sm" :class="i <= r.rating ? 'text-yellow-400' : 'text-gray-200'">&#9733;</span>
              </div>
              <p class="font-body text-sm text-gray-600 leading-relaxed">{{ r.text || 'Без комментария' }}</p>
            </div>
          </div>

          <div v-else class="text-center py-20">
            <p class="font-body text-gray-400 mb-2">Отзывов пока нет</p>
            <p class="font-body text-sm text-gray-300">Будьте первым, кто поделится впечатлениями</p>
          </div>
        </div>

        <div class="lg:sticky lg:top-28 lg:self-start">
          <div v-if="auth.isAuthenticated" class="bg-white border border-gray-100 p-8">
            <h2 class="font-heading text-2xl font-bold text-gray-900 mb-6">Оставить отзыв</h2>
            <form @submit.prevent="submitReview" class="space-y-5">
              <div>
                <label class="font-body text-xs font-semibold tracking-wider uppercase text-gray-500 mb-2 block">Мастер</label>
                <CustomSelect
                  v-model="form.master_id"
                  :options="masterOptions"
                  placeholder="Выберите мастера"
                />
              </div>
              <div>
                <label class="font-body text-xs font-semibold tracking-wider uppercase text-gray-500 mb-2 block">Оценка</label>
                <div class="flex gap-1">
                  <button
                    v-for="i in 5" :key="i" type="button"
                    @click="form.rating = i"
                    class="text-3xl transition-colors"
                    :class="i <= form.rating ? 'text-yellow-400' : 'text-gray-200 hover:text-yellow-300'"
                  >&#9733;</button>
                </div>
              </div>
              <div>
                <label class="font-body text-xs font-semibold tracking-wider uppercase text-gray-500 mb-2 block">Комментарий</label>
                <textarea v-model="form.text" rows="4" class="input" placeholder="Расскажите о вашем опыте..."></textarea>
              </div>
              <button
                type="submit"
                :disabled="submitting"
                class="w-full font-body text-xs font-semibold tracking-widest uppercase bg-gray-900 text-white px-6 py-4 hover:bg-gray-800 transition-all duration-300 disabled:opacity-50"
              >
                {{ submitting ? 'Отправка...' : 'Отправить отзыв' }}
              </button>
            </form>
          </div>

          <div v-else class="bg-primary-50 p-8 text-center">
            <div class="w-16 h-16 mx-auto mb-5 rounded-full bg-white flex items-center justify-center">
              <svg class="w-7 h-7 text-primary-500" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" d="M7.5 8.25h9m-9 3H12m-9.75 1.51c0 1.6 1.123 2.994 2.707 3.227 1.087.16 2.185.283 3.293.369V21l4.076-4.076a1.526 1.526 0 0 1 1.037-.443 48.282 48.282 0 0 0 5.68-.494c1.584-.233 2.707-1.626 2.707-3.228V6.741c0-1.602-1.123-2.995-2.707-3.228A48.394 48.394 0 0 0 12 3c-2.392 0-4.744.175-7.043.513C3.373 3.746 2.25 5.14 2.25 6.741v6.018Z" />
              </svg>
            </div>
            <h3 class="font-heading text-xl font-bold text-gray-900 mb-3">Поделитесь впечатлениями</h3>
            <p class="font-body text-sm text-gray-500 leading-relaxed mb-6">
              Войдите в аккаунт, чтобы оставить отзыв о наших мастерах
            </p>
            <router-link
              to="/login"
              class="inline-block font-body text-xs font-semibold tracking-widest uppercase border border-gray-900 text-gray-900 px-8 py-3.5 hover:bg-gray-900 hover:text-white transition-all duration-300"
            >
              Войти
            </router-link>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted } from 'vue'
import { getReviews, createReview } from '../api/reviews'
import { getMasters } from '../api/masters'
import { useAuthStore } from '../stores/auth'
import { useToast } from '../composables/useToast'
import Loader from '../components/Loader.vue'
import CustomSelect from '../components/CustomSelect.vue'

const auth = useAuthStore()
const toast = useToast()
const reviews = ref([])
const masters = ref([])
const loading = ref(true)
const submitting = ref(false)
const form = reactive({ master_id: '', rating: 5, text: '' })

const masterOptions = computed(() =>
  masters.value.map(m => ({ value: m.id, label: m.full_name }))
)

const avgRatingNum = computed(() => {
  if (!reviews.value.length) return 0
  return reviews.value.reduce((sum, r) => sum + r.rating, 0) / reviews.value.length
})

const avgRating = computed(() => avgRatingNum.value.toFixed(1))

function getInitials(name) {
  if (!name) return '?'
  return name.split(' ').map(w => w[0]).join('').toUpperCase().slice(0, 2)
}

function formatDate(d) {
  return new Date(d).toLocaleDateString('ru-RU', { day: 'numeric', month: 'long', year: 'numeric' })
}

async function loadData() {
  loading.value = true
  try {
    const [rRes, mRes] = await Promise.all([getReviews(), getMasters()])
    reviews.value = rRes.data
    masters.value = mRes.data
  } catch {} finally { loading.value = false }
}

async function submitReview() {
  if (!form.master_id) { toast.error('Выберите мастера'); return }
  submitting.value = true
  try {
    await createReview({ master_id: Number(form.master_id), rating: form.rating, text: form.text })
    toast.success('Отзыв отправлен!')
    form.master_id = ''
    form.rating = 5
    form.text = ''
    await loadData()
  } catch (e) {
    toast.error(e.response?.data?.detail || 'Ошибка')
  } finally { submitting.value = false }
}

onMounted(loadData)
</script>

<style scoped>
.input {
  @apply w-full border border-gray-200 px-4 py-3 font-body text-sm text-gray-700 outline-none
         focus:border-gray-900 transition-colors;
}
</style>
