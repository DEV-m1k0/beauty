<template>
  <div class="bg-white rounded-xl shadow-sm border border-gray-100 p-6 hover:shadow-md transition-shadow text-center">
    <div class="w-20 h-20 bg-primary-100 rounded-full flex items-center justify-center mx-auto mb-4">
      <span class="text-2xl text-primary-600 font-bold">{{ initials }}</span>
    </div>
    <h3 class="font-semibold text-lg text-gray-800">{{ master.full_name }}</h3>
    <p class="text-primary-500 text-sm mb-2">{{ master.specialization }}</p>
    <p class="text-gray-400 text-xs mb-3">Опыт: {{ master.experience_years }} лет</p>
    <p v-if="master.bio" class="text-gray-500 text-sm">{{ master.bio }}</p>
  </div>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  master: { type: Object, required: true },
})

const initials = computed(() =>
  props.master.full_name
    .split(' ')
    .map((w) => w[0])
    .join('')
    .toUpperCase()
    .slice(0, 2)
)
</script>
