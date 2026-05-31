import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '../stores/auth'

import MainLayout from '../layouts/MainLayout.vue'
import Home from '../views/Home.vue'
import Services from '../views/Services.vue'
import Masters from '../views/Masters.vue'
import Reviews from '../views/Reviews.vue'
import Login from '../views/Login.vue'
import Register from '../views/Register.vue'
import MyAppointments from '../views/MyAppointments.vue'
import NewAppointment from '../views/NewAppointment.vue'
import Profile from '../views/Profile.vue'
import MasterAppointments from '../views/MasterAppointments.vue'
import Privacy from '../views/Privacy.vue'
import Terms from '../views/Terms.vue'
import AdminPanel from '../views/admin/AdminPanel.vue'

const routes = [
  {
    path: '/',
    component: MainLayout,
    children: [
      { path: '', name: 'home', component: Home },
      { path: 'services', name: 'services', component: Services },
      { path: 'masters', name: 'masters', component: Masters },
      { path: 'reviews', name: 'reviews', component: Reviews },
      { path: 'login', name: 'login', component: Login },
      { path: 'register', name: 'register', component: Register },
      { path: 'my-appointments', name: 'my-appointments', component: MyAppointments, meta: { auth: true } },
      { path: 'new-appointment', name: 'new-appointment', component: NewAppointment, meta: { auth: true } },
      { path: 'profile', name: 'profile', component: Profile, meta: { auth: true } },
      { path: 'master/appointments', name: 'master-appointments', component: MasterAppointments, meta: { auth: true } },
      { path: 'privacy', name: 'privacy', component: Privacy },
      { path: 'terms', name: 'terms', component: Terms },
      { path: 'admin', name: 'admin', component: AdminPanel, meta: { admin: true } },
    ],
  },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

router.beforeEach(async (to) => {
  const auth = useAuthStore()
  if (auth.isAuthenticated && !auth.user) {
    await auth.fetchUser()
  }
  if (to.meta.auth && !auth.isAuthenticated) {
    return { name: 'login' }
  }
  if (to.meta.admin && (!auth.isAuthenticated || !auth.isAdmin)) {
    return { name: 'home' }
  }
})

export default router
