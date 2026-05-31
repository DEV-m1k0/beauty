<template>
  <div>
    <section class="relative h-72 md:h-80 overflow-hidden">
      <img
        src="https://images.unsplash.com/photo-1560066984-138dadb4c035?w=1920&q=80"
        alt="Услуги салона"
        class="absolute inset-0 w-full h-full object-cover"
      />
      <div class="absolute inset-0 bg-gradient-to-t from-black/70 via-black/40 to-black/20"></div>
      <div class="absolute inset-0 flex flex-col justify-end p-8 md:p-16 lg:p-20">
        <h1 class="font-heading text-4xl md:text-5xl font-bold text-white drop-shadow-lg">Наши услуги</h1>
      </div>
    </section>

    <section class="max-w-7xl mx-auto px-6 lg:px-10 py-16">
      <div class="flex flex-wrap gap-3 mb-12 justify-center">
        <button
          @click="selectedCategory = null"
          class="font-body text-xs font-semibold tracking-widest uppercase px-6 py-2.5 border transition-all duration-300"
          :class="!selectedCategory
            ? 'bg-gray-900 text-white border-gray-900'
            : 'bg-transparent text-gray-500 border-gray-300 hover:border-gray-900 hover:text-gray-900'"
        >
          Все
        </button>
        <button
          v-for="cat in categories"
          :key="cat.id"
          @click="selectedCategory = cat.id"
          class="font-body text-xs font-semibold tracking-widest uppercase px-6 py-2.5 border transition-all duration-300"
          :class="selectedCategory === cat.id
            ? 'bg-gray-900 text-white border-gray-900'
            : 'bg-transparent text-gray-500 border-gray-300 hover:border-gray-900 hover:text-gray-900'"
        >
          {{ cat.name }}
        </button>
      </div>

      <Loader v-if="loading" />

      <div v-else class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
        <div
          v-for="s in filteredServices"
          :key="s.id"
          class="group bg-white overflow-hidden border border-gray-100 hover:shadow-xl transition-all duration-300"
        >
          <div class="relative h-56 overflow-hidden">
            <img
              v-if="s.image_url"
              :src="s.image_url"
              :alt="s.name"
              class="w-full h-full object-cover transition-transform duration-500 group-hover:scale-105"
            />
            <div v-else class="w-full h-full bg-gradient-to-br from-primary-100 to-primary-50 flex items-center justify-center">
              <svg class="w-12 h-12 text-primary-300" fill="none" stroke="currentColor" stroke-width="1" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" d="M9.813 15.904 9 18.75l-.813-2.846a4.5 4.5 0 0 0-3.09-3.09L2.25 12l2.846-.813a4.5 4.5 0 0 0 3.09-3.09L9 5.25l.813 2.846a4.5 4.5 0 0 0 3.09 3.09L15.75 12l-2.846.813a4.5 4.5 0 0 0-3.09 3.09Z" />
              </svg>
            </div>
            <span v-if="s.category_name" class="absolute top-4 left-4 font-body text-[10px] font-semibold tracking-widest uppercase bg-white/90 backdrop-blur-sm text-gray-700 px-3 py-1">
              {{ s.category_name }}
            </span>
          </div>

          <div class="p-6">
            <div class="flex justify-between items-start mb-3">
              <h3 class="font-heading text-xl font-bold text-gray-900 leading-tight">{{ s.name }}</h3>
              <span class="font-body text-lg font-bold text-primary-600 whitespace-nowrap ml-4">{{ s.price }} ₽</span>
            </div>
            <p class="font-body text-sm text-gray-400 leading-relaxed mb-5 line-clamp-2">
              {{ s.description || 'Профессиональная процедура в нашем салоне' }}
            </p>
            <div class="flex items-center justify-between">
              <div class="flex items-center gap-1.5 text-gray-300">
                <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" d="M12 6v6h4.5m4.5 0a9 9 0 1 1-18 0 9 9 0 0 1 18 0Z" />
                </svg>
                <span class="font-body text-xs">{{ s.duration_minutes }} мин</span>
              </div>
              <router-link
                to="/new-appointment"
                class="font-body text-xs font-semibold tracking-wider uppercase text-gray-900 border-b border-gray-900 pb-0.5 hover:text-primary-600 hover:border-primary-600 transition-colors"
              >
                Записаться
              </router-link>
            </div>
          </div>
        </div>
      </div>

      <p v-if="!loading && !filteredServices.length" class="font-body text-gray-400 text-center py-20">
        В этой категории пока нет услуг
      </p>
    </section>

    <section class="bg-primary-50 py-16">
      <div class="max-w-3xl mx-auto px-6 text-center">
        <h2 class="font-heading text-3xl md:text-4xl font-bold text-gray-900 mb-4">Не нашли нужную услугу?</h2>
        <p class="font-body text-gray-500 mb-8">Свяжитесь с нами — мы подберём процедуру индивидуально для вас</p>
        <router-link
          to="/new-appointment"
          class="inline-block font-body text-xs font-semibold tracking-widest uppercase bg-gray-900 text-white px-10 py-4 hover:bg-gray-800 transition-all duration-300"
        >
          Записаться на консультацию
        </router-link>
      </div>
    </section>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { getServices } from '../api/services'
import { getCategories } from '../api/categories'
import Loader from '../components/Loader.vue'

const services = ref([])
const categories = ref([])
const selectedCategory = ref(null)
const loading = ref(true)

const filteredServices = computed(() =>
  selectedCategory.value
    ? services.value.filter((s) => s.category_id === selectedCategory.value)
    : services.value
)

onMounted(async () => {
  try {
    const [sRes, cRes] = await Promise.all([getServices(), getCategories()])
    services.value = sRes.data
    categories.value = cRes.data
  } catch {} finally { loading.value = false }
})
</script>
