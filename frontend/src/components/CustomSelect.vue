<template>
  <div class="relative" ref="wrapper">
    <button
      type="button"
      @click="open = !open"
      class="w-full flex items-center justify-between bg-white border text-left transition-colors"
      :class="[
        open ? 'border-gray-900' : 'border-gray-200 hover:border-gray-400',
        sizeClass,
      ]"
    >
      <span :class="modelValue ? 'text-gray-900' : 'text-gray-400'" class="font-body text-sm truncate">
        {{ selectedLabel || placeholder }}
      </span>
      <svg
        class="w-4 h-4 text-gray-400 shrink-0 transition-transform duration-200"
        :class="open ? 'rotate-180' : ''"
        fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"
      >
        <path stroke-linecap="round" stroke-linejoin="round" d="m6 9 6 6 6-6" />
      </svg>
    </button>

    <Transition name="dropdown">
      <div
        v-if="open"
        class="absolute z-50 left-0 right-0 mt-1 bg-white border border-gray-200 shadow-lg max-h-60 overflow-y-auto"
      >
        <div
          v-if="placeholder"
          @click="select('')"
          class="px-4 py-2.5 font-body text-sm text-gray-400 cursor-pointer hover:bg-gray-50 transition-colors"
        >
          {{ placeholder }}
        </div>
        <div
          v-for="opt in options"
          :key="opt.value"
          @click="select(opt.value)"
          class="px-4 py-2.5 font-body text-sm cursor-pointer transition-colors"
          :class="opt.value == modelValue
            ? 'bg-gray-900 text-white'
            : 'text-gray-700 hover:bg-gray-50'"
        >
          {{ opt.label }}
        </div>
      </div>
    </Transition>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted } from 'vue'

const props = defineProps({
  modelValue: { type: [String, Number], default: '' },
  options: { type: Array, required: true },
  placeholder: { type: String, default: 'Выберите...' },
  size: { type: String, default: 'md' },
})

const emit = defineEmits(['update:modelValue'])

const open = ref(false)
const wrapper = ref(null)

const sizeClass = computed(() =>
  props.size === 'sm' ? 'px-3 py-2 text-xs' : 'px-4 py-3'
)

const selectedLabel = computed(() => {
  const found = props.options.find((o) => o.value == props.modelValue)
  return found ? found.label : ''
})

function select(val) {
  emit('update:modelValue', val)
  open.value = false
}

function onClickOutside(e) {
  if (wrapper.value && !wrapper.value.contains(e.target)) {
    open.value = false
  }
}

onMounted(() => document.addEventListener('click', onClickOutside))
onUnmounted(() => document.removeEventListener('click', onClickOutside))
</script>

<style scoped>
.dropdown-enter-active { animation: dropIn 0.15s ease-out; }
.dropdown-leave-active { animation: dropIn 0.1s ease-in reverse; }
@keyframes dropIn {
  from { opacity: 0; transform: translateY(-4px); }
  to { opacity: 1; transform: translateY(0); }
}
</style>
