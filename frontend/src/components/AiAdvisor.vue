<script setup>
import { ref } from 'vue'
import { askAi } from '../api/ai'

const question = ref('')
const answer = ref('')
const loading = ref(false)
const error = ref('')

const examples = [
  'Хочу привести лицо в порядок перед свадьбой',
  'Какой массаж мне выбрать после рабочей недели?',
  'Подскажи бережный уход для сухих волос',
]

async function ask(text) {
  const q = (text ?? question.value ?? '').trim()
  if (!q) return
  question.value = q
  loading.value = true
  error.value = ''
  answer.value = ''
  try {
    const data = await askAi(q)
    answer.value = data?.answer || 'Ответ пуст.'
  } catch (e) {
    error.value = e?.response?.data?.detail || e?.message || 'AI-сервис недоступен'
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <section class="bg-primary-50/40 py-20">
    <div class="container mx-auto px-6 max-w-3xl">
      <div class="bg-white rounded-3xl border border-primary-100 p-8 md:p-10 shadow-sm">
        <div class="flex items-center gap-3 mb-2">
          <span class="text-3xl">💄</span>
          <h2 class="font-heading text-3xl text-gray-900">AI-стилист</h2>
        </div>
        <p class="text-gray-500 mb-6 font-body">
          Опишите задачу — подскажу услугу и мастера из нашего салона.
        </p>

        <form @submit.prevent="ask()" class="flex flex-col sm:flex-row gap-3 mb-4">
          <input
            v-model="question"
            type="text"
            placeholder="Например: освежить причёску перед собеседованием"
            class="flex-1 px-4 py-3 rounded-xl border border-gray-200 focus:border-primary-400 focus:outline-none font-body"
            :disabled="loading"
          />
          <button
            type="submit"
            class="px-6 py-3 rounded-xl bg-gray-900 text-white font-body font-semibold uppercase tracking-wider text-sm hover:bg-gray-800 disabled:opacity-50 transition"
            :disabled="loading || !question.trim()"
          >
            {{ loading ? 'Думаю…' : 'Спросить' }}
          </button>
        </form>

        <div class="flex flex-wrap gap-2 mb-4">
          <button
            v-for="ex in examples"
            :key="ex"
            type="button"
            @click="ask(ex)"
            class="text-xs px-3 py-1.5 rounded-full bg-primary-50 hover:bg-primary-100 text-primary-700"
            :disabled="loading"
          >
            {{ ex }}
          </button>
        </div>

        <div v-if="error" class="text-red-600 text-sm mb-3">{{ error }}</div>

        <div
          v-if="answer"
          class="bg-primary-50/40 rounded-2xl p-5 whitespace-pre-line text-gray-800 leading-relaxed font-body"
        >
          {{ answer }}
        </div>
      </div>
    </div>
  </section>
</template>
