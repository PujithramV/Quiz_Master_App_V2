<template>
  <div class="user-dashboard d-flex min-vh-100" style="background: #f3f7fa;">
    <GlobalSearch />
    <!-- Sidebar -->
    <aside class="sidebar bg-white border-end p-3" style="width: 220px;">
      <div class="mb-4 text-center">
        <span class="fs-4 fw-bold">Welcome, {{ userFullName || 'User' }}</span>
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
          <a class="nav-link" :class="{active: isActive('/user_summary')}" @click="go('/user_summary')">Summary</a>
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
              <th class="fw-bold">Quiz ID</th>
              <th class="fw-bold">Quiz</th>
              <th class="fw-bold">No. of Questions</th>
              <th class="fw-bold">Subject</th>
              <th class="fw-bold">Chapter</th>
              <th class="fw-bold">Date</th>
              <th class="fw-bold">Time</th>
              <th class="fw-bold">Duration (min)</th>
              <th class="fw-bold">Operation</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="quiz in quizzes" :key="quiz.qz_id">
              <td>{{ quiz.qz_id }}</td>
              <td>{{ quiz.qz_name }}</td>
              <td>{{ quiz.num_questions }}</td>
              <td>{{ quiz.subject }}</td>
              <td>{{ quiz.chapter }}</td>
              <td>{{ quiz.date }}</td>
              <td>
                {{ quiz.start_time ? quiz.start_time.slice(11, 16) : '' }}
                -
                {{ quiz.end_time ? quiz.end_time.slice(11, 16) : '' }}
              </td>
              <td>{{ quiz.time_dur }}</td>
              <td>
                <button
                  class="btn btn-sm btn-outline-warning"
                  @click="startQuiz(quiz.qz_id)"
                  :disabled="!canAttemptQuiz(quiz)"
                >
                  Start
                </button>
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
import GlobalSearch from '@/components/GlobalSearch.vue'

const router = useRouter()
const quizzes = ref([])
const userFullName = ref('')

onMounted(async () => {
  const token = localStorage.getItem('authToken')
  if (!token) {
    router.push('/login')
    return
  }
  try {
    // Fetch user profile to get full name
    const profileRes = await fetch('http://localhost:5000/api/user_profile', {
      headers: {
        'Content-Type': 'application/json',
        'Authentication-Token': token
      }
    })
    if (profileRes.ok) {
      const profileData = await profileRes.json()
      userFullName.value = profileData.full_name || ''
    }

    const response = await fetch('http://localhost:5000/api/user_dashboard_quizzes', {
      headers: {
        'Content-Type': 'application/json',
        'Authentication-Token': token
      }
    })
    if (response.status === 401 || response.status === 403) {
      localStorage.clear()
      router.push('/login')
      return
    }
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

// Restrict quiz attempt to only the specified date and time frame
function canAttemptQuiz(quiz) {
  if (!quiz.start_time || !quiz.end_time) return false;

  // Parse start and end as Date objects (these handle ISO strings correctly)
  const start = new Date(quiz.start_time);
  const end = new Date(quiz.end_time);
  const now = new Date();

  // Only allow if now is between start and end
  return now >= start && now <= end;
}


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
