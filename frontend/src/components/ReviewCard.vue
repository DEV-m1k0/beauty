<template>
  <div class="bg-white rounded-xl shadow-sm border border-gray-100 p-6">
    <div class="flex justify-between items-start mb-3">
      <div>
        <p class="font-semibold text-gray-800">{{ review.client_name }}</p>
        <p class="text-xs text-gray-400">о мастере: {{ review.master_name }}</p>
      </div>
      <div class="flex text-yellow-400">
        <span v-for="i in 5" :key="i">{{ i <= review.rating ? '★' : '☆' }}</span>
      </div>
    </div>
    <p class="text-gray-600 text-sm">{{ review.text || 'Без комментария' }}</p>
    <p v-if="review.created_at" class="text-xs text-gray-300 mt-2">
      {{ new Date(review.created_at).toLocaleDateString('ru-RU') }}
    </p>
  </div>
</template>

<script setup>
defineProps({
  review: { type: Object, required: true },
})
</script>
