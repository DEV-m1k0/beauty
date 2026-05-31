<template>
  <div>
    <section class="relative h-72 md:h-80 overflow-hidden">
      <img
        src="https://images.unsplash.com/photo-1521590832167-7bcbfaa6381f?w=1920&q=80"
        alt="Мастера салона"
        class="absolute inset-0 w-full h-full object-cover"
      />
      <div class="absolute inset-0 bg-gradient-to-t from-black/70 via-black/40 to-black/20"></div>
      <div class="absolute inset-0 flex flex-col justify-end p-8 md:p-16 lg:p-20">
        <p class="font-body text-xs font-semibold tracking-widest uppercase text-primary-300 mb-3">Команда профессионалов</p>
        <h1 class="font-heading text-4xl md:text-5xl font-bold text-white drop-shadow-lg">Наши мастера</h1>
      </div>
    </section>

    <section class="max-w-7xl mx-auto px-6 lg:px-10 py-20">
      <div class="text-center mb-14 max-w-2xl mx-auto">
        <p class="font-body text-gray-500 leading-relaxed">
          Каждый мастер нашей студии — это профессионал с многолетним опытом,
          индивидуальным стилем и искренней любовью к своему делу.
        </p>
      </div>

      <Loader v-if="loading" />

      <div v-else class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-x-8 gap-y-14">
        <div v-for="m in masters" :key="m.id" class="group">
          <div class="relative overflow-hidden mb-6 aspect-[3/4]">
            <img
              v-if="m.photo_url"
              :src="m.photo_url"
              :alt="m.full_name"
              class="w-full h-full object-cover transition-transform duration-500 group-hover:scale-105"
            />
            <div v-else class="w-full h-full bg-gradient-to-br from-primary-100 to-primary-50 flex items-center justify-center">
              <span class="font-heading text-5xl font-bold text-primary-300">{{ initials(m.full_name) }}</span>
            </div>
          </div>

          <div>
            <h3 class="font-heading text-2xl font-bold text-gray-900 mb-1">{{ m.full_name }}</h3>
            <p class="font-body text-sm text-primary-500 font-medium mb-3">{{ m.specialization }}</p>
            <div class="flex items-center gap-4 mb-4">
              <span class="font-body text-xs text-gray-400">
                <span class="text-gray-900 font-semibold">{{ m.experience_years }}</span> лет опыта
              </span>
            </div>
            <p v-if="m.bio" class="font-body text-sm text-gray-500 leading-relaxed mb-5">{{ m.bio }}</p>
            <router-link
              to="/new-appointment"
              class="inline-block font-body text-xs font-semibold tracking-wider uppercase text-gray-900 border-b border-gray-900 pb-0.5 hover:text-primary-600 hover:border-primary-600 transition-colors"
            >
              Записаться
            </router-link>
          </div>
        </div>
      </div>

      <p v-if="!loading && !masters.length" class="font-body text-gray-400 text-center py-20">
        Мастера пока не добавлены
      </p>
    </section>

    <section class="py-24">
      <div class="max-w-7xl mx-auto px-6 lg:px-10">
        <div class="bg-primary-50 grid grid-cols-1 lg:grid-cols-2 overflow-hidden">
          <div class="h-64 lg:h-auto">
            <img
              src="https://images.unsplash.com/photo-1560066984-138dadb4c035?w=800&q=80"
              alt="Запишитесь"
              class="w-full h-full object-cover"
            />
          </div>
          <div class="flex flex-col justify-center px-8 py-12 md:px-14 lg:px-16">
            <h2 class="font-heading text-3xl md:text-4xl font-bold text-gray-900 mb-4">
              Нашли своего мастера?
            </h2>
            <p class="font-body text-gray-500 leading-relaxed mb-8">
              Запишитесь онлайн прямо сейчас — выберите удобное время и услугу в пару кликов.
            </p>
            <div>
              <router-link
                to="/new-appointment"
                class="inline-block font-body text-xs font-semibold tracking-widest uppercase bg-gray-900 text-white px-10 py-4 hover:bg-gray-800 transition-all duration-300"
              >
                Записаться на приём
              </router-link>
            </div>
          </div>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { getMasters } from '../api/masters'
import Loader from '../components/Loader.vue'

const masters = ref([])
const loading = ref(true)

function initials(name) {
  return name
    .split(' ')
    .map((w) => w[0])
    .join('')
    .toUpperCase()
    .slice(0, 2)
}

onMounted(async () => {
  try { masters.value = (await getMasters()).data } catch {} finally { loading.value = false }
})
</script>
