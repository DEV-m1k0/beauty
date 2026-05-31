<template>
  <header class="fixed top-0 left-0 right-0 z-50 transition-all duration-300"
    :class="scrolled ? 'bg-white/95 backdrop-blur-md shadow-sm' : ''"
  >
    <div v-if="!scrolled" class="absolute inset-x-0 top-0 h-40 bg-gradient-to-b from-black/70 via-black/40 to-transparent pointer-events-none"></div>
    <div class="px-6 lg:px-10">
      <div class="flex items-center justify-between h-20">
        <div class="w-10 flex items-center md:hidden">
          <button @click="open = !open" :class="scrolled ? 'text-gray-800' : 'text-white drop-shadow-md'">
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path v-if="!open" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M4 6h16M4 12h16M4 18h16" />
              <path v-else stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M6 18L18 6M6 6l12 12" />
            </svg>
          </button>
        </div>

        <router-link to="/" class="absolute left-1/2 -translate-x-1/2">
          <span class="font-heading text-2xl md:text-3xl font-bold tracking-wide whitespace-nowrap"
            :class="scrolled ? 'text-gray-900' : 'text-white drop-shadow-lg'"
          >
            Личный Стилист
          </span>
        </router-link>

        <div class="ml-auto flex items-center gap-4">
          <template v-if="auth.isAuthenticated">
            <router-link v-if="auth.isAdmin" to="/admin"
              class="hidden md:block text-xs font-body font-semibold tracking-wider uppercase"
              :class="scrolled ? 'text-gray-600 hover:text-gray-900' : 'text-white drop-shadow-md hover:text-white/80'">
              Админ
            </router-link>
            <button @click="logout" class="hidden md:block text-xs font-body font-semibold tracking-wider uppercase"
              :class="scrolled ? 'text-gray-400 hover:text-red-500' : 'text-white/80 drop-shadow-md hover:text-white'">
              Выйти
            </button>
          </template>
          <template v-else>
            <router-link to="/login" class="hidden md:block text-xs font-body font-semibold tracking-wider uppercase"
              :class="scrolled ? 'text-gray-600 hover:text-gray-900' : 'text-white drop-shadow-md hover:text-white/80'">
              Войти
            </router-link>
          </template>
          <router-link to="/new-appointment"
            class="hidden md:inline-block font-body text-xs font-semibold tracking-widest uppercase px-5 py-2.5 border transition-all duration-300"
            :class="scrolled
              ? 'border-gray-900 text-gray-900 hover:bg-gray-900 hover:text-white'
              : 'border-white text-white drop-shadow-md hover:bg-white hover:text-gray-900'"
          >
            Записаться онлайн
          </router-link>
        </div>
      </div>

      <nav class="hidden md:flex justify-center gap-8 pb-4 -mt-1">
        <router-link v-for="link in navLinks" :key="link.to" :to="link.to"
          class="font-body text-xs font-medium tracking-widest uppercase transition-colors duration-300"
          :class="scrolled ? 'text-gray-500 hover:text-gray-900' : 'text-white/80 drop-shadow-md hover:text-white'"
        >
          {{ link.label }}
        </router-link>
      </nav>
    </div>

    <Transition name="slide">
      <div v-if="open" class="md:hidden bg-white border-t shadow-lg">
        <div class="px-6 py-4 space-y-3">
          <router-link v-for="link in navLinks" :key="link.to" :to="link.to"
            class="block font-body text-sm font-medium text-gray-700 hover:text-primary-600 tracking-wide"
            @click="open = false"
          >
            {{ link.label }}
          </router-link>
          <template v-if="auth.isAuthenticated">
            <router-link to="/my-appointments" class="block font-body text-sm font-medium text-gray-700 hover:text-primary-600" @click="open = false">Мои записи</router-link>
            <router-link to="/profile" class="block font-body text-sm font-medium text-gray-700 hover:text-primary-600" @click="open = false">Профиль</router-link>
            <template v-if="auth.isAdmin">
              <div class="pt-2 border-t">
                <router-link to="/admin" class="block font-body text-sm font-medium text-gray-700 hover:text-primary-600 py-1" @click="open = false">Панель администратора</router-link>
              </div>
            </template>
            <button @click="logout(); open = false" class="block font-body text-sm text-red-500 hover:text-red-700 pt-2 border-t w-full text-left">Выйти</button>
          </template>
          <template v-else>
            <div class="pt-2 border-t flex gap-3">
              <router-link to="/login" class="font-body text-sm font-medium text-gray-700 hover:text-primary-600" @click="open = false">Войти</router-link>
              <router-link to="/register" class="font-body text-sm font-medium text-primary-600 hover:text-primary-700" @click="open = false">Регистрация</router-link>
            </div>
          </template>
          <router-link to="/new-appointment" @click="open = false"
            class="block text-center font-body text-xs font-semibold tracking-widest uppercase px-5 py-3 bg-gray-900 text-white hover:bg-gray-800 transition-colors">
            Записаться онлайн
          </router-link>
        </div>
      </div>
    </Transition>
  </header>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'

const auth = useAuthStore()
const router = useRouter()
const open = ref(false)
const scrollY = ref(0)

const scrolled = computed(() => scrollY.value > 50)

const navLinks = computed(() => {
  const links = [
    { to: '/', label: 'Главная' },
    { to: '/services', label: 'Услуги' },
    { to: '/masters', label: 'Мастера' },
    { to: '/reviews', label: 'Отзывы' },
  ]
  if (auth.isAuthenticated) {
    if (auth.isMaster) {
      links.push({ to: '/master/appointments', label: 'Мои клиенты' })
    }
    links.push({ to: '/my-appointments', label: 'Мои записи' })
    links.push({ to: '/profile', label: 'Профиль' })
  }
  return links
})

function onScroll() {
  scrollY.value = window.scrollY
}

onMounted(() => window.addEventListener('scroll', onScroll))
onUnmounted(() => window.removeEventListener('scroll', onScroll))

function logout() {
  auth.logout()
  router.push('/')
}
</script>

<style scoped>
.dropdown-item {
  @apply block px-4 py-2 text-sm font-body text-gray-600 hover:bg-gray-50 hover:text-gray-900 transition-colors;
}
.slide-enter-active,
.slide-leave-active {
  transition: all 0.3s ease;
}
.slide-enter-from,
.slide-leave-to {
  opacity: 0;
  transform: translateY(-10px);
}
</style>
