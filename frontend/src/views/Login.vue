<template>
  <div class="min-h-screen grid grid-cols-1 lg:grid-cols-2">
    <div class="hidden lg:block relative">
      <img
        src="https://images.unsplash.com/photo-1560066984-138dadb4c035?w=1200&q=80"
        alt="Салон красоты"
        class="absolute inset-0 w-full h-full object-cover"
      />
      <div class="absolute inset-0 bg-black/30"></div>
      <div class="absolute inset-0 flex flex-col justify-end p-16">
        <router-link to="/" class="font-heading text-3xl font-bold text-white drop-shadow-lg mb-4">Личный Стилист</router-link>
        <p class="font-body text-white/70 text-sm leading-relaxed max-w-sm">
          Войдите в личный кабинет, чтобы управлять записями, оставлять отзывы и получать персональные предложения.
        </p>
      </div>
    </div>

    <div class="flex items-center justify-center px-6 py-16 lg:px-16">
      <div class="w-full max-w-md">
        <router-link to="/" class="lg:hidden block text-center mb-10">
          <span class="font-heading text-2xl font-bold text-gray-900">Личный Стилист</span>
        </router-link>

        <h1 class="font-heading text-3xl md:text-4xl font-bold text-gray-900 mb-2">Вход</h1>
        <p class="font-body text-sm text-gray-400 mb-10">Войдите в свой аккаунт</p>

        <form @submit.prevent="handleLogin" class="space-y-5">
          <div>
            <label class="font-body text-xs font-semibold tracking-wider uppercase text-gray-500 mb-2 block">Email</label>
            <input v-model="email" type="email" required class="input" placeholder="email@example.com" />
          </div>
          <div>
            <label class="font-body text-xs font-semibold tracking-wider uppercase text-gray-500 mb-2 block">Пароль</label>
            <input v-model="password" type="password" required class="input" placeholder="Введите пароль" />
          </div>

          <p v-if="error" class="font-body text-sm text-red-500">{{ error }}</p>

          <button
            type="submit"
            :disabled="loading"
            class="w-full font-body text-xs font-semibold tracking-widest uppercase bg-gray-900 text-white px-6 py-4 hover:bg-gray-800 transition-all duration-300 disabled:opacity-50"
          >
            {{ loading ? 'Вход...' : 'Войти' }}
          </button>
        </form>

        <p class="font-body text-sm text-gray-400 text-center mt-8">
          Нет аккаунта?
          <router-link to="/register" class="text-gray-900 font-semibold border-b border-gray-900 pb-0.5 hover:text-primary-600 hover:border-primary-600 transition-colors">
            Зарегистрироваться
          </router-link>
        </p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'

const auth = useAuthStore()
const router = useRouter()
const email = ref('')
const password = ref('')
const error = ref('')
const loading = ref(false)

async function handleLogin() {
  error.value = ''
  loading.value = true
  try {
    await auth.login(email.value, password.value)
    router.push('/')
  } catch (e) {
    error.value = e.response?.data?.detail || 'Ошибка входа'
  } finally { loading.value = false }
}
</script>

<style scoped>
.input {
  @apply w-full border border-gray-200 px-4 py-3 font-body text-sm text-gray-700 outline-none
    focus:border-gray-900 transition-colors;
}
</style>
