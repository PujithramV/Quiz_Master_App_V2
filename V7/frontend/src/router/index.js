import { createRouter, createWebHistory } from 'vue-router'
import LoginForm from '@/components/LoginForm.vue'
import AdminDashboard from '@/components/AdminDashboard.vue'
import UserDashboard from '@/components/UserDashboard.vue'
import RegisterForm from '@/components/RegisterForm.vue'


const routes = [
  { path: '/login', name: 'Login', component: LoginForm },
  { path: '/register', name: 'Register', component: RegisterForm },
  { path: '/admin', name: 'AdminDashboard', component: AdminDashboard },
  { path: '/dashboard', name: 'UserDashboard', component: UserDashboard },
  { path: '/', redirect: '/login' }
];

const router = createRouter({
  history: createWebHistory(),
  routes,
})

export default router
