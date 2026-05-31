<template>
  <div>
    <section class="relative w-full h-screen overflow-hidden">
      <video
        class="absolute inset-0 w-full h-full object-cover"
        autoplay
        muted
        loop
        playsinline
        poster="https://images.unsplash.com/photo-1560066984-138dadb4c035?w=1920&q=80"
      >
        <source src="https://cdn.pixabay.com/video/2019/12/07/29916-378294445_large.mp4" type="video/mp4" />
      </video>

      <div class="absolute inset-0 bg-gradient-to-t from-black/80 via-black/40 to-black/20"></div>

      <div class="absolute inset-0 flex flex-col justify-end p-8 md:p-16 lg:p-20">
        <div class="max-w-2xl">
          <h1 class="font-heading text-4xl md:text-5xl lg:text-6xl font-bold text-white leading-tight mb-6 drop-shadow-xl"
              style="text-shadow: 0 2px 20px rgba(0,0,0,0.5)">
            Откройте свою лучшую версию с
            <span class="italic">&laquo;Личный Стилист&raquo;</span>
          </h1>

          <p class="font-body text-base md:text-lg text-white/90 font-light leading-relaxed mb-10 max-w-xl drop-shadow-lg"
             style="text-shadow: 0 1px 10px rgba(0,0,0,0.4)">
            Ощутите профессиональный уход в расслабляющей атмосфере с процедурами,
            созданными для того, чтобы подчеркнуть вашу естественную красоту
            и повысить уверенность в себе.
          </p>

          <div class="flex flex-col sm:flex-row gap-4">
            <router-link
              to="/new-appointment"
              class="inline-flex items-center justify-center font-body text-xs font-semibold tracking-widest uppercase
                     bg-white text-gray-900 px-8 py-4
                     hover:bg-gray-100 transition-all duration-300"
            >
              Записаться на прием
            </router-link>
            <router-link
              to="/services"
              class="inline-flex items-center justify-center font-body text-xs font-semibold tracking-widest uppercase
                     bg-transparent text-white border border-white px-8 py-4
                     hover:bg-white hover:text-gray-900 transition-all duration-300"
            >
              Узнать больше
            </router-link>
          </div>
        </div>
      </div>
    </section>

    <section class="py-24">
      <div class="max-w-7xl mx-auto px-6 lg:px-10">
        <div class="grid grid-cols-1 lg:grid-cols-2 gap-12 lg:gap-20 items-center">
          <div>
            <p class="font-body text-xs font-semibold tracking-widest uppercase text-primary-500 mb-4">О нашей студии</p>
            <h2 class="font-heading text-3xl md:text-4xl lg:text-5xl font-bold text-gray-900 leading-tight mb-6">
              Место, где красота становится искусством
            </h2>
            <p class="font-body text-gray-500 leading-relaxed mb-5">
              «Личный Стилист» — это пространство, созданное для тех, кто ценит индивидуальный
              подход и высокое качество. Мы объединили талантливых мастеров, премиальную косметику
              и атмосферу заботы, чтобы каждый визит становился особенным.
            </p>
            <p class="font-body text-gray-500 leading-relaxed mb-8">
              Наша философия проста: подчеркнуть то, что уже заложено природой.
              Мы не следуем шаблонам — мы создаём образы, которые отражают вашу
              уникальность и помогают чувствовать себя уверенно каждый день.
            </p>
            <div class="flex flex-wrap gap-10 mb-10">
              <div>
                <p class="font-heading text-4xl font-bold text-gray-900">12+</p>
                <p class="font-body text-sm text-gray-400 mt-1">лет опыта</p>
              </div>
              <div>
                <p class="font-heading text-4xl font-bold text-gray-900">30+</p>
                <p class="font-body text-sm text-gray-400 mt-1">мастеров</p>
              </div>
              <div>
                <p class="font-heading text-4xl font-bold text-gray-900">10k+</p>
                <p class="font-body text-sm text-gray-400 mt-1">довольных клиентов</p>
              </div>
            </div>
            <router-link to="/services"
              class="inline-block font-body text-xs font-semibold tracking-widest uppercase border border-gray-900 text-gray-900 px-8 py-3.5 hover:bg-gray-900 hover:text-white transition-all duration-300">
              Наши услуги
            </router-link>
          </div>

          <div class="relative">
            <div class="overflow-hidden">
              <img
                src="https://images.unsplash.com/photo-1560066984-138dadb4c035?w=800&q=80"
                alt="Интерьер салона красоты"
                class="w-full h-[500px] lg:h-[600px] object-cover"
              />
            </div>
            <div class="absolute -bottom-4 -left-4 w-full h-full border border-primary-300 -z-10"></div>
          </div>
        </div>
      </div>
    </section>

    <section class="py-24">
      <div class="max-w-7xl mx-auto px-6 lg:px-10">
        <div class="grid grid-cols-1 lg:grid-cols-2 gap-12 lg:gap-20 items-start">
          <div>
            <Loader v-if="loadingServices" />
            <div v-else class="grid grid-cols-2 gap-6">
              <router-link
                v-for="s in services.slice(0, 4)"
                :key="s.id"
                to="/services"
                class="group relative block h-56 overflow-hidden"
              >
                <img
                  v-if="s.image_url"
                  :src="s.image_url"
                  :alt="s.name"
                  class="absolute inset-0 w-full h-full object-cover transition-transform duration-500 group-hover:scale-105"
                />
                <div v-else class="absolute inset-0 bg-gradient-to-br from-primary-100 to-primary-50"></div>
                <div class="absolute inset-0 bg-gradient-to-t from-black/70 via-black/20 to-transparent"></div>
                <div class="absolute inset-0 flex flex-col justify-end p-5">
                  <h3 class="font-body text-sm font-semibold text-white mb-1 drop-shadow-md">
                    {{ s.name }}
                  </h3>
                  <p class="font-body text-xs text-white/70 leading-relaxed line-clamp-2 drop-shadow-sm">
                    {{ s.description || 'Профессиональная процедура в нашем салоне' }}
                  </p>
                </div>
              </router-link>
            </div>
          </div>

          <div class="lg:sticky lg:top-28">
            <p class="font-body text-xs font-semibold tracking-widest uppercase text-primary-500 mb-4">Что мы предлагаем</p>
            <h2 class="font-heading text-3xl md:text-4xl lg:text-5xl font-bold text-gray-900 leading-tight mb-6">
              Услуги, созданные для вашей красоты
            </h2>
            <p class="font-body text-gray-500 leading-relaxed mb-8">
              От стрижки до комплексного ухода — каждая процедура выполняется
              с вниманием к деталям и заботой о вашем комфорте.
            </p>
            <router-link to="/services"
              class="inline-block font-body text-xs font-semibold tracking-widest uppercase border border-gray-900 text-gray-900 px-8 py-3.5 hover:bg-gray-900 hover:text-white transition-all duration-300">
              Все услуги
            </router-link>
          </div>
        </div>
      </div>
    </section>

    <section class="py-24">
      <div class="max-w-7xl mx-auto px-6 lg:px-10">
        <div class="bg-primary-50 grid grid-cols-1 lg:grid-cols-2 overflow-hidden">
          <div class="h-72 lg:h-auto">
            <img
              src="https://images.unsplash.com/photo-1522337360788-8b13dee7a37e?w=800&q=80"
              alt="Салон красоты"
              class="w-full h-full object-cover"
            />
          </div>

          <div class="flex flex-col justify-center px-8 py-12 md:px-14 lg:px-16">
            <p class="font-body text-5xl md:text-6xl lg:text-7xl font-bold text-primary-600 mb-2">
              -10%
            </p>
            <p class="font-body text-xs font-semibold tracking-widest uppercase text-primary-400 mb-6">
              на первый визит
            </p>
            <p class="font-body text-gray-600 leading-relaxed mb-8">
              Ощутите роскошь и профессионализм в студии красоты
              <span class="text-gray-900 font-medium">&laquo;Личный Стилист&raquo;</span>.
              Запишитесь на приём уже сегодня и позвольте нам сделать вас ещё прекраснее.
            </p>
            <div>
              <router-link
                to="/new-appointment"
                class="inline-block font-body text-xs font-semibold tracking-widest uppercase bg-primary-500 text-white px-8 py-4 hover:bg-primary-600 transition-all duration-300"
              >
                Получить скидку
              </router-link>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="py-24">
      <div class="max-w-7xl mx-auto px-6 lg:px-10">
        <div class="grid grid-cols-1 lg:grid-cols-2 gap-12 lg:gap-20 items-center">
          <div class="relative lg:order-last">
            <div class="overflow-hidden">
              <img
                src="https://img.freepik.com/premium-photo/room-with-picture-woman-wall_1096357-382.jpg?semt=ais_hybrid&w=740&q=80"
                alt="Почему выбирают нас"
                class="w-full h-[500px] lg:h-[600px] object-cover"
              />
            </div>
            <div class="absolute -bottom-4 -right-4 w-full h-full border border-primary-300 -z-10"></div>
          </div>

          <div>
            <p class="font-body text-xs font-semibold tracking-widest uppercase text-primary-500 mb-4">Наши преимущества</p>
            <h2 class="font-heading text-3xl md:text-4xl lg:text-5xl font-bold text-gray-900 leading-tight mb-10">
              Почему выбирают нас
            </h2>

            <div class="space-y-8">
              <div class="flex gap-5">
                <div class="w-12 h-12 shrink-0 rounded-full bg-primary-50 flex items-center justify-center">
                  <svg class="w-5 h-5 text-primary-500" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" d="M9.813 15.904 9 18.75l-.813-2.846a4.5 4.5 0 0 0-3.09-3.09L2.25 12l2.846-.813a4.5 4.5 0 0 0 3.09-3.09L9 5.25l.813 2.846a4.5 4.5 0 0 0 3.09 3.09L15.75 12l-2.846.813a4.5 4.5 0 0 0-3.09 3.09ZM18.259 8.715 18 9.75l-.259-1.035a3.375 3.375 0 0 0-2.455-2.456L14.25 6l1.036-.259a3.375 3.375 0 0 0 2.455-2.456L18 2.25l.259 1.035a3.375 3.375 0 0 0 2.455 2.456L21.75 6l-1.036.259a3.375 3.375 0 0 0-2.455 2.456Z" />
                  </svg>
                </div>
                <div>
                  <h3 class="font-body text-base font-semibold text-gray-900 mb-1">Премиальная косметика</h3>
                  <p class="font-body text-sm text-gray-500 leading-relaxed">Работаем только с профессиональными брендами мирового уровня — результат виден с первой процедуры.</p>
                </div>
              </div>

              <div class="flex gap-5">
                <div class="w-12 h-12 shrink-0 rounded-full bg-primary-50 flex items-center justify-center">
                  <svg class="w-5 h-5 text-primary-500" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" d="M15.75 6a3.75 3.75 0 1 1-7.5 0 3.75 3.75 0 0 1 7.5 0ZM4.501 20.118a7.5 7.5 0 0 1 14.998 0A17.933 17.933 0 0 1 12 21.75c-2.676 0-5.216-.584-7.499-1.632Z" />
                  </svg>
                </div>
                <div>
                  <h3 class="font-body text-base font-semibold text-gray-900 mb-1">Опытные мастера</h3>
                  <p class="font-body text-sm text-gray-500 leading-relaxed">Наши стилисты регулярно проходят обучение и следят за последними тенденциями индустрии красоты.</p>
                </div>
              </div>

              <div class="flex gap-5">
                <div class="w-12 h-12 shrink-0 rounded-full bg-primary-50 flex items-center justify-center">
                  <svg class="w-5 h-5 text-primary-500" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" d="M21 8.25c0-2.485-2.099-4.5-4.688-4.5-1.935 0-3.597 1.126-4.312 2.733-.715-1.607-2.377-2.733-4.313-2.733C5.1 3.75 3 5.765 3 8.25c0 7.22 9 12 9 12s9-4.78 9-12Z" />
                  </svg>
                </div>
                <div>
                  <h3 class="font-body text-base font-semibold text-gray-900 mb-1">Индивидуальный подход</h3>
                  <p class="font-body text-sm text-gray-500 leading-relaxed">Каждый клиент — особенный. Мы подбираем процедуры, учитывая ваши пожелания и особенности.</p>
                </div>
              </div>

              <div class="flex gap-5">
                <div class="w-12 h-12 shrink-0 rounded-full bg-primary-50 flex items-center justify-center">
                  <svg class="w-5 h-5 text-primary-500" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" d="M12 6v6h4.5m4.5 0a9 9 0 1 1-18 0 9 9 0 0 1 18 0Z" />
                  </svg>
                </div>
                <div>
                  <h3 class="font-body text-base font-semibold text-gray-900 mb-1">Удобная запись онлайн</h3>
                  <p class="font-body text-sm text-gray-500 leading-relaxed">Выбирайте мастера, услугу и время — всё за пару кликов, без звонков и ожидания.</p>
                </div>
              </div>

              <div class="flex gap-5">
                <div class="w-12 h-12 shrink-0 rounded-full bg-primary-50 flex items-center justify-center">
                  <svg class="w-5 h-5 text-primary-500" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" d="M9 12.75 11.25 15 15 9.75m-3-7.036A11.959 11.959 0 0 1 3.598 6 11.99 11.99 0 0 0 3 9.749c0 5.592 3.824 10.29 9 11.623 5.176-1.332 9-6.03 9-11.622 0-1.31-.21-2.571-.598-3.751h-.152c-3.196 0-6.1-1.248-8.25-3.285Z" />
                  </svg>
                </div>
                <div>
                  <h3 class="font-body text-base font-semibold text-gray-900 mb-1">Гарантия качества</h3>
                  <p class="font-body text-sm text-gray-500 leading-relaxed">Мы уверены в каждой процедуре и несём ответственность за результат — ваша красота в надёжных руках.</p>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <AiAdvisor />
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { getServices } from '../api/services'
import Loader from '../components/Loader.vue'
import AiAdvisor from '../components/AiAdvisor.vue'

const services = ref([])
const loadingServices = ref(true)

onMounted(async () => {
  try { services.value = (await getServices()).data } catch {} finally { loadingServices.value = false }
})
</script>
