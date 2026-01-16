<template>
  <div class="user-dashboard d-flex min-vh-100" style="background: #f3f7fa;">
    <!-- Sidebar -->
    <aside class="sidebar bg-white border-end p-3" style="width: 220px;">
      <div class="mb-4 text-center">
        <span class="fs-4 fw-bold">User Panel</span>
      </div>
      <ul class="nav flex-column gap-2">
        <li class="nav-item">
          <a class="nav-link" :class="{active: isActive('/dashboard')}" @click="go('/dashboard')">Home</a>
        </li>
        <li class="nav-item">
          <a class="nav-link" :class="{active: isActive('/profile')}" @click="go('/profile')">Profile</a>
        </li>
        <li class="nav-item">
          <a class="nav-link" :class="{active: isActive('/scores')}" @click="go('/scores')">Scores</a>
        </li>
        <li class="nav-item">
          <a class="nav-link" :class="{active: isActive('/summary')}" @click="go('/summary')">Summary</a>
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
        <h5 class="mb-3">Available Quizzes</h5>
        <table class="table table-hover align-middle">
          <thead>
            <tr>
              <th>Quiz ID</th>
              <th>Quiz</th>
              <th>No. of Questions</th>
              <th>Subject</th>
              <th>Chapter</th>
              <th>Date</th>
              <th>Time</th>
              <th>Duration</th>
              <th>Operation</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="quiz in quizzes" :key="quiz.id">
              <td>{{ quiz.id }}</td>
              <td>{{ quiz.name }}</td>
              <td>{{ quiz.num_questions }}</td>
              <td>{{ quiz.subject }}</td>
              <td>{{ quiz.chapter }}</td>
              <td>{{ quiz.date }}</td>
              <td>{{ quiz.time }}</td>
              <td>{{ quiz.duration }}</td>
              <td>
                <button class="btn btn-sm btn-success" @click="startQuiz(quiz.id)">Start</button>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </main>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()
const quizzes = ref([])

onMounted(async () => {
  const token = localStorage.getItem('authToken')
  if (!token) {
    router.push('/login')
    return
  }
  try {
    const response = await fetch('http://localhost:5000/api/user_dashboard_quizzes', {
      headers: {
        'Content-Type': 'application/json',
        'Authentication-Token': token
      }
    })
    if (response.ok) {
      quizzes.value = await response.json()
    } else {
      quizzes.value = []
    }
  } catch (err) {
    quizzes.value = []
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
function startQuiz(quizId) {
  // You can route to the quiz-taking page, e.g.:
  router.push(`/quizzes/${quizId}`)
}
</script>

<style scoped>
.user-dashboard {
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
