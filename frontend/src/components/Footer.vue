<template>
  <footer class="bg-gray-900 text-white">
    <div class="max-w-7xl mx-auto px-6 lg:px-10 pt-20 pb-12">
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-12 lg:gap-8">

        <div class="lg:col-span-1">
          <router-link to="/" class="inline-block mb-5">
            <span class="font-heading text-2xl font-bold tracking-wide text-white">Личный Стилист</span>
          </router-link>
          <p class="font-body text-sm text-white/50 leading-relaxed mb-6">
            Пространство, где профессионализм встречается с заботой. Мы создаём образы, которые подчёркивают вашу уникальность.
          </p>
          <div class="flex gap-4">
            <a href="#" class="w-10 h-10 rounded-full border border-white/20 flex items-center justify-center hover:bg-white hover:text-gray-900 transition-all duration-300 text-white/60">
              <svg class="w-4 h-4" fill="currentColor" viewBox="0 0 24 24"><path d="M24 12.073c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.99 4.388 10.954 10.125 11.854v-8.385H7.078v-3.47h3.047V9.43c0-3.007 1.792-4.669 4.533-4.669 1.312 0 2.686.235 2.686.235v2.953H15.83c-1.491 0-1.956.925-1.956 1.874v2.25h3.328l-.532 3.47h-2.796v8.385C19.612 23.027 24 18.062 24 12.073z"/></svg>
            </a>
            <a href="#" class="w-10 h-10 rounded-full border border-white/20 flex items-center justify-center hover:bg-white hover:text-gray-900 transition-all duration-300 text-white/60">
              <svg class="w-4 h-4" fill="currentColor" viewBox="0 0 24 24"><path d="M12 2.163c3.204 0 3.584.012 4.85.07 3.252.148 4.771 1.691 4.919 4.919.058 1.265.069 1.645.069 4.849 0 3.205-.012 3.584-.069 4.849-.149 3.225-1.664 4.771-4.919 4.919-1.266.058-1.644.07-4.85.07-3.204 0-3.584-.012-4.849-.07-3.26-.149-4.771-1.699-4.919-4.92-.058-1.265-.07-1.644-.07-4.849 0-3.204.013-3.583.07-4.849.149-3.227 1.664-4.771 4.919-4.919 1.266-.057 1.645-.069 4.849-.069zM12 0C8.741 0 8.333.014 7.053.072 2.695.272.273 2.69.073 7.052.014 8.333 0 8.741 0 12c0 3.259.014 3.668.072 4.948.2 4.358 2.618 6.78 6.98 6.98C8.333 23.986 8.741 24 12 24c3.259 0 3.668-.014 4.948-.072 4.354-.2 6.782-2.618 6.979-6.98.059-1.28.073-1.689.073-4.948 0-3.259-.014-3.667-.072-4.947-.196-4.354-2.617-6.78-6.979-6.98C15.668.014 15.259 0 12 0zm0 5.838a6.162 6.162 0 100 12.324 6.162 6.162 0 000-12.324zM12 16a4 4 0 110-8 4 4 0 010 8zm6.406-11.845a1.44 1.44 0 100 2.881 1.44 1.44 0 000-2.881z"/></svg>
            </a>
            <a href="#" class="w-10 h-10 rounded-full border border-white/20 flex items-center justify-center hover:bg-white hover:text-gray-900 transition-all duration-300 text-white/60">
              <svg class="w-4 h-4" fill="currentColor" viewBox="0 0 24 24"><path d="M19.59 6.69a4.83 4.83 0 01-3.77-4.25V2h-3.45v13.67a2.89 2.89 0 01-2.88 2.5 2.89 2.89 0 01-2.89-2.89 2.89 2.89 0 012.89-2.89c.28 0 .54.04.79.1v-3.5a6.37 6.37 0 00-.79-.05A6.34 6.34 0 003.15 15.2a6.34 6.34 0 0010.86 4.46 6.28 6.28 0 001.88-4.48V8.73a8.32 8.32 0 004.88 1.56V6.84a4.85 4.85 0 01-1.18-.15z"/></svg>
            </a>
            <a href="#" class="w-10 h-10 rounded-full border border-white/20 flex items-center justify-center hover:bg-white hover:text-gray-900 transition-all duration-300 text-white/60">
              <svg class="w-4 h-4" fill="currentColor" viewBox="0 0 24 24"><path d="M9.417 15.181l-.397 5.584c.568 0 .814-.244 1.109-.537l2.663-2.545 5.518 4.041c1.012.564 1.725.267 1.998-.931L23.93 3.821l.001-.001c.321-1.496-.541-2.081-1.527-1.714l-21.29 8.151c-1.453.564-1.431 1.374-.247 1.741l5.443 1.693L18.953 5.2c.528-.33 1.012-.148.614.21l-10.15 9.971z"/></svg>
            </a>
          </div>
        </div>

        <div>
          <h4 class="font-body text-xs font-semibold tracking-widest uppercase text-white/40 mb-5">Навигация</h4>
          <ul class="space-y-3">
            <li><router-link to="/" class="font-body text-sm text-white/60 hover:text-white transition-colors">Главная</router-link></li>
            <li><router-link to="/services" class="font-body text-sm text-white/60 hover:text-white transition-colors">Услуги</router-link></li>
            <li><router-link to="/masters" class="font-body text-sm text-white/60 hover:text-white transition-colors">Мастера</router-link></li>
            <li><router-link to="/reviews" class="font-body text-sm text-white/60 hover:text-white transition-colors">Отзывы</router-link></li>
            <li><router-link to="/new-appointment" class="font-body text-sm text-white/60 hover:text-white transition-colors">Записаться</router-link></li>
          </ul>
        </div>

        <div>
          <h4 class="font-body text-xs font-semibold tracking-widest uppercase text-white/40 mb-5">Время работы</h4>
          <ul class="space-y-3 font-body text-sm text-white/60">
            <li class="flex justify-between"><span>Понедельник — Пятница</span><span class="text-white/80">9:00 — 21:00</span></li>
            <li class="flex justify-between"><span>Суббота</span><span class="text-white/80">10:00 — 20:00</span></li>
            <li class="flex justify-between"><span>Воскресенье</span><span class="text-white/80">10:00 — 18:00</span></li>
          </ul>
        </div>

        <div>
          <h4 class="font-body text-xs font-semibold tracking-widest uppercase text-white/40 mb-5">Контакты</h4>
          <ul class="space-y-4">
            <li class="flex items-start gap-3">
              <svg class="w-5 h-5 text-primary-400 mt-0.5 shrink-0" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M15 10.5a3 3 0 1 1-6 0 3 3 0 0 1 6 0Z" /><path stroke-linecap="round" stroke-linejoin="round" d="M19.5 10.5c0 7.142-7.5 11.25-7.5 11.25S4.5 17.642 4.5 10.5a7.5 7.5 0 1 1 15 0Z" /></svg>
              <span class="font-body text-sm text-white/60">г. Курск, ул. Красоты, д. 1</span>
            </li>
            <li class="flex items-start gap-3">
              <svg class="w-5 h-5 text-primary-400 mt-0.5 shrink-0" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M2.25 6.75c0 8.284 6.716 15 15 15h2.25a2.25 2.25 0 0 0 2.25-2.25v-1.372c0-.516-.351-.966-.852-1.091l-4.423-1.106c-.44-.11-.902.055-1.173.417l-.97 1.293c-.282.376-.769.542-1.21.38a12.035 12.035 0 0 1-7.143-7.143c-.162-.441.004-.928.38-1.21l1.293-.97c.363-.271.527-.734.417-1.173L6.963 3.102a1.125 1.125 0 0 0-1.091-.852H4.5A2.25 2.25 0 0 0 2.25 4.5v2.25Z" /></svg>
              <span class="font-body text-sm text-white/60">+7 (999) 123-45-67</span>
            </li>
            <li class="flex items-start gap-3">
              <svg class="w-5 h-5 text-primary-400 mt-0.5 shrink-0" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M21.75 6.75v10.5a2.25 2.25 0 0 1-2.25 2.25h-15a2.25 2.25 0 0 1-2.25-2.25V6.75m19.5 0A2.25 2.25 0 0 0 19.5 4.5h-15a2.25 2.25 0 0 0-2.25 2.25m19.5 0v.243a2.25 2.25 0 0 1-1.07 1.916l-7.5 4.615a2.25 2.25 0 0 1-2.36 0L3.32 8.91a2.25 2.25 0 0 1-1.07-1.916V6.75" /></svg>
              <span class="font-body text-sm text-white/60">info@salon-stilist.ru</span>
            </li>
          </ul>
        </div>
      </div>
    </div>

    <div class="border-t border-white/10">
      <div class="max-w-7xl mx-auto px-6 lg:px-10 py-6 flex flex-col md:flex-row justify-between items-center gap-3">
        <p class="font-body text-xs text-white/30">
          &copy; 2026 Салон красоты &laquo;Личный Стилист&raquo;. Все права защищены.
        </p>
        <div class="flex gap-6">
          <router-link to="/privacy" class="font-body text-xs text-white/30 hover:text-white/60 transition-colors">Политика конфиденциальности</router-link>
          <router-link to="/terms" class="font-body text-xs text-white/30 hover:text-white/60 transition-colors">Пользовательское соглашение</router-link>
        </div>
      </div>
    </div>
  </footer>
</template>
