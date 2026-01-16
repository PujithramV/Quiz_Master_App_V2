<template>
  <aside class="sidebar bg-white border-end p-3" style="width: 220px;">
    <div class="mb-4 text-center">
      <span class="fs-4 fw-bold">Admin Panel</span>
    </div>
    <ul class="nav flex-column gap-2">
      <li class="nav-item">
        <a class="nav-link" :class="{active: isActive('/admin')}" @click="go('/admin')">Home</a>
      </li>
      <li class="nav-item">
        <a class="nav-link" :class="{active: isActive('/admin/users')}" @click="go('/admin/users')">Users</a>
      </li>
      <li class="nav-item">
        <a class="nav-link" :class="{active: isActive('/admin/quizzes')}" @click="go('/admin/quizzes')">Quizzes</a>
      </li>
      <li class="nav-item">
        <a class="nav-link" :class="{active: isActive('/admin/summary')}" @click="go('/admin/summary')">Summary</a>
      </li>
      <li class="nav-item mt-3">
        <a class="nav-link text-danger" @click="logout">Logout</a>
      </li>
    </ul>
  </aside>
</template>

<script setup>
import { useRouter } from 'vue-router'
const router = useRouter()

function go(path) {
  router.push(path)
}
function isActive(path) {
  return router.currentRoute.value.path === path
}
function logout() {
  localStorage.clear()
  router.push('/login')
}
</script>

<style scoped>
.sidebar {
  min-height: 100vh;
  border-radius: 0 18px 18px 0;
  box-shadow: 2px 0 16px 0 rgba(31, 38, 135, 0.05);
}
.nav-link.active {
  font-weight: bold;
  background: #f3f7fa;
  border-radius: 8px;
}
</style>
