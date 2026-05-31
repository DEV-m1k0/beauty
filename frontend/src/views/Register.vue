<template>
  <div class="min-h-screen grid grid-cols-1 lg:grid-cols-2">
    <div class="flex items-center justify-center px-6 py-16 lg:px-16 order-2 lg:order-1">
      <div class="w-full max-w-md">
        <router-link to="/" class="lg:hidden block text-center mb-10">
          <span class="font-heading text-2xl font-bold text-gray-900">Личный Стилист</span>
        </router-link>

        <h1 class="font-heading text-3xl md:text-4xl font-bold text-gray-900 mb-2">Регистрация</h1>
        <p class="font-body text-sm text-gray-400 mb-10">Создайте аккаунт, чтобы записаться онлайн</p>

        <form @submit.prevent="handleRegister" class="space-y-5">
          <div>
            <label class="font-body text-xs font-semibold tracking-wider uppercase text-gray-500 mb-2 block">Полное имя</label>
            <input v-model="form.full_name" required class="input" placeholder="Иванова Мария" />
          </div>
          <div>
            <label class="font-body text-xs font-semibold tracking-wider uppercase text-gray-500 mb-2 block">Email</label>
            <input v-model="form.email" type="email" required class="input" placeholder="email@example.com" />
          </div>
          <div>
            <label class="font-body text-xs font-semibold tracking-wider uppercase text-gray-500 mb-2 block">Телефон</label>
            <input v-model="form.phone" class="input" placeholder="+7 (999) 123-45-67" />
          </div>
          <div>
            <label class="font-body text-xs font-semibold tracking-wider uppercase text-gray-500 mb-2 block">Пароль</label>
            <input v-model="form.password" type="password" required class="input" minlength="6" placeholder="Минимум 6 символов" />
          </div>

          <p v-if="error" class="font-body text-sm text-red-500">{{ error }}</p>

          <button
            type="submit"
            :disabled="loading"
            class="w-full font-body text-xs font-semibold tracking-widest uppercase bg-gray-900 text-white px-6 py-4 hover:bg-gray-800 transition-all duration-300 disabled:opacity-50"
          >
            {{ loading ? 'Регистрация...' : 'Зарегистрироваться' }}
          </button>
        </form>

        <p class="font-body text-sm text-gray-400 text-center mt-8">
          Уже есть аккаунт?
          <router-link to="/login" class="text-gray-900 font-semibold border-b border-gray-900 pb-0.5 hover:text-primary-600 hover:border-primary-600 transition-colors">
            Войти
          </router-link>
        </p>
      </div>
    </div>

    <div class="hidden lg:block relative order-1 lg:order-2">
      <img
        src="https://images.unsplash.com/photo-1522337360788-8b13dee7a37e?w=1200&q=80"
        alt="Салон красоты"
        class="absolute inset-0 w-full h-full object-cover"
      />
      <div class="absolute inset-0 bg-black/30"></div>
      <div class="absolute inset-0 flex flex-col justify-end p-16">
        <router-link to="/" class="font-heading text-3xl font-bold text-white drop-shadow-lg mb-4">Личный Стилист</router-link>
        <p class="font-body text-white/70 text-sm leading-relaxed max-w-sm">
          Присоединяйтесь к нам — онлайн-запись, персональные рекомендации
          и скидка 10% на первый визит.
        </p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'
import { useToast } from '../composables/useToast'

const auth = useAuthStore()
const router = useRouter()
const toast = useToast()
const form = reactive({ full_name: '', email: '', phone: '', password: '' })
const error = ref('')
const loading = ref(false)

async function handleRegister() {
  error.value = ''
  loading.value = true
  try {
    await auth.register(form)
    toast.success('Регистрация успешна! Войдите в систему.')
    router.push('/login')
  } catch (e) {
    error.value = e.response?.data?.detail || 'Ошибка регистрации'
  } finally { loading.value = false }
}
</script>

<style scoped>
.input {
  @apply w-full border border-gray-200 px-4 py-3 font-body text-sm text-gray-700 outline-none
    focus:border-gray-900 transition-colors;
}
</style>
