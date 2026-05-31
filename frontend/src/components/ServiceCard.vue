<template>
  <div class="bg-white rounded-xl shadow-sm border border-gray-100 p-6 hover:shadow-md transition-shadow">
    <div class="flex justify-between items-start mb-2">
      <h3 class="font-semibold text-lg text-gray-800">{{ service.name }}</h3>
      <span class="text-primary-600 font-bold text-lg whitespace-nowrap ml-3">{{ service.price }} ₽</span>
    </div>
    <p v-if="service.category_name" class="text-xs text-primary-400 mb-2">{{ service.category_name }}</p>
    <p class="text-gray-500 text-sm mb-3">{{ service.description || 'Описание скоро появится' }}</p>
    <div class="flex justify-between items-center">
      <span class="text-xs text-gray-400">{{ service.duration_minutes }} мин</span>
      <router-link v-if="showButton" to="/new-appointment" class="text-sm text-primary-500 hover:text-primary-700 font-medium">
        Записаться →
      </router-link>
    </div>
  </div>
</template>

<script setup>
defineProps({
  service: { type: Object, required: true },
  showButton: { type: Boolean, default: true },
})
</script>
