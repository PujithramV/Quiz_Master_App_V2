<template>
  <div class="admin-dashboard d-flex min-vh-100" style="background: #f3f7fa;">
    <!-- Sidebar -->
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

    <!-- Main Content -->
    <main class="flex-grow-1 p-4" style="background: #f3f7fa;">
      <h1 class="mb-4">Dashboard</h1>
      <div class="card glass shadow-sm p-3">
        <h5 class="mb-3">Subjects</h5>
        <table class="table table-hover align-middle">
          <thead>
            <tr>
              <th>Subject Code</th>
              <th>Subject Name</th>
              <th>About</th>
              <th>Operation</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="subject in subjects" :key="subject.code">
              <td>{{ subject.code }}</td>
              <td>{{ subject.name }}</td>
              <td>{{ subject.about }}</td>
              <td>
                <button class="btn btn-sm btn-success me-1">Open</button>
                <button class="btn btn-sm btn-info me-1">Edit</button>
                <button class="btn btn-sm btn-danger">Delete</button>
              </td>
            </tr>
          </tbody>
        </table>
        <button class="btn btn-outline-primary mt-3">New Subject</button>
      </div>
    </main>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()
const subjects = ref([])

onMounted(async () => {
  const token = localStorage.getItem('authToken')
  if (!token) {
    router.push('/login')
    return
  }
  try {
    const response = await fetch('http://localhost:5000/api/subjects', {
      headers: {
        'Content-Type': 'application/json',
        'Authentication-Token': token
      }
    })
    if (response.ok) {
      subjects.value = await response.json()
    } else {
      subjects.value = []
    }
  } catch (err) {
    subjects.value = []
    router.push('/login')
  }
})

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
.admin-dashboard {
  min-height: 100vh;
}
.sidebar {
  min-height: 100vh;
  border-radius: 0 18px 18px 0;
  box-shadow: 2px 0 16px 0 rgba(31, 38, 135, 0.05);
}
.glass {
  background: rgba(255, 255, 255, 0.25) !important;
  backdrop-filter: blur(16px) saturate(180%);
  -webkit-backdrop-filter: blur(16px) saturate(180%);
  border: 1.5px solid rgba(255, 255, 255, 0.3);
  border-radius: 18px;
}
.card {
  border-radius: 18px;
}
.nav-link.active {
  font-weight: bold;
  background: #f3f7fa;
  border-radius: 8px;
}
</style>