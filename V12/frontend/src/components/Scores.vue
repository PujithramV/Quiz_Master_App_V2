<template>
  <div class="user-dashboard d-flex min-vh-100" style="background: #f3f7fa;">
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
          <a class="nav-link" :class="{active: isActive('/summary')}" @click="go('/user_summary')">Summary</a>
        </li>
        <li class="nav-item mt-3">
          <a class="nav-link text-danger" @click="logout">Logout</a>
        </li>
      </ul>
    </aside>

    <!-- Main Content -->
    <main class="flex-grow-1 p-4" style="background: #f3f7fa;">
      <h1 class="mb-4">Scores</h1>
      <div class="card glass shadow-sm p-3">
        <h5 class="mb-3">Quiz Scores</h5>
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
              <th class="fw-bold">Duration</th>
              <th class="fw-bold">Score</th>
            </tr>
          </thead>
          <tbody>
            <tr
              v-for="score in scores"
              :key="score.qz_id"
              :class="{'missed-quiz-row': score.final_score === null || score.final_score === undefined}"
            >
              <td>{{ score.qz_id }}</td>
              <td>{{ score.qz_name }}</td>
              <td>{{ score.num_questions }}</td>
              <td>{{ score.subject }}</td>
              <td>{{ score.chapter }}</td>
              <td>{{ score.date }}</td>
              <td>
                <span v-if="score.time">
                  {{ typeof score.time === 'string' && score.time.includes('-')
                    ? score.time
                    : (score.time ? score.time : '') }}
                </span>
                <span v-else>
                  {{ score.start_time && score.end_time
                    ? score.start_time.slice(11, 16) + ' - ' + score.end_time.slice(11, 16)
                    : '' }}
                </span>
              </td>
              <td>{{ score.time_dur }}</td>
              <td>
                <span
                  v-if="score.final_score !== null && score.final_score !== undefined"
                  class="badge bg-success fs-6 score-badge"
                >
                  {{ score.final_score }} <span class="score-outof">/ {{ score.num_questions }}</span>
                </span>
                <span
                  v-else
                  class="badge bg-secondary fs-6 missed-quiz-badge"
                >
                  <i>None</i> <span class="score-outof">/ {{ score.num_questions }}</span>
                </span>
              </td>
            </tr>
            <tr v-if="loaded && scores.length === 0">
              <td colspan="10" class="text-center text-muted">No scores found.</td>
            </tr>
          </tbody>
        </table>
        <div v-if="message" class="alert alert-info text-center mt-3">{{ message }}</div>
      </div>
    </main>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()
const scores = ref([])
const message = ref('')
const loaded = ref(false)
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
    const response = await fetch('http://localhost:5000/api/user_scores', {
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
      scores.value = await response.json()
    } else {
      scores.value = []
      message.value = 'Failed to load scores.'
    }
  } catch {
    scores.value = []
    message.value = 'Network error.'
  }
  loaded.value = true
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
.user-dashboard {
  min-height: 100vh;
}
.sidebar {
  min-height: 100vh;
  border-radius: 0 18px 18px 0;
  box-shadow: 2px 0 16px 0 rgba(31, 38, 135, 0.05);
}
.glass {
  background: rgba(255,255,255,0.25) !important;
  backdrop-filter: blur(16px) saturate(180%);
  border: 1.5px solid rgba(255,255,255,0.3);
  border-radius: 24px;
}
.card {
  border-radius: 24px;
}
.form-label {
  font-weight: 500;
}
.badge {
  font-size: 1em;
  padding: 0.5em 0.8em;
  color: #fff !important; /* Ensures badge text is always white */
}
.score-badge {
  background: #28a745 !important;
  color: #fff !important;
}
.missed-quiz-row {
  opacity: 0.5;
  background: #f5f5f5 !important;
  font-style: italic;
}
.missed-quiz-badge {
  background: #b2b2b2 !important;
  color: #fff !important;
  font-style: italic;
}
.score-outof {
  color: #fff !important;
  opacity: 0.9;
  font-size: 0.95em;
}
.text-muted {
  color: #888 !important;
}
</style>
