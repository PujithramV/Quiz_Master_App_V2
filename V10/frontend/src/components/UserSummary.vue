<template>
  <div class="user-dashboard d-flex min-vh-100" style="background: #f3f7fa;">
    <!-- Sidebar -->
    <aside class="sidebar bg-white border-end p-3" style="width: 220px;">
      <div class="mb-4 text-center">
        <span class="fs-4 fw-bold">Welcome, {{ userFullName || 'User' }}</span>
      </div>
      <ul class="nav flex-column gap-2">
        <li class="nav-item" v-for="item in navItems" :key="item.path">
          <a class="nav-link" :class="{active: isActive(item.path)}" @click="go(item.path)">{{ item.label }}</a>
        </li>
        <li class="nav-item mt-3">
          <a class="nav-link text-danger" @click="logout">Logout</a>
        </li>
      </ul>
    </aside>

    <!-- Main Content -->
    <main class="flex-grow-1 p-4" style="background: #f3f7fa;">
      <h1 class="mb-4">Summary</h1>
      <div class="card glass shadow-sm p-4">
        <div class="row mb-4">
          <div class="col-md-3 col-6 text-center">
            <div class="summary-metric">
              <div class="summary-value">{{ summary.total_attempted }}</div>
              <div class="summary-label">Quizzes Attempted</div>
            </div>
          </div>
          <div class="col-md-3 col-6 text-center">
            <div class="summary-metric">
              <div class="summary-value">{{ summary.total_quizzes }}</div>
              <div class="summary-label">Total Quizzes</div>
            </div>
          </div>
          <div class="col-md-3 col-6 text-center">
            <div class="summary-metric">
              <div class="summary-value">{{ summary.total_correct }}</div>
              <div class="summary-label">Correct Answers</div>
            </div>
          </div>
          <div class="col-md-3 col-6 text-center">
            <div class="summary-metric">
              <div class="summary-value">{{ summary.total_questions_attempted }}</div>
              <div class="summary-label">Questions Attempted</div>
            </div>
          </div>
        </div>
        <h5 class="mb-4">Performance Overview</h5>
        <div v-if="Object.keys(summary.subject_stats || {}).length">
          <div class="row">
            <div class="col-lg-7 mb-4 mb-lg-0">
              <canvas id="userBarChart" height="120"></canvas>
            </div>
            <div class="col-lg-3" style="margin-left: 130px;">
              <canvas id="userPieChart" height="120"></canvas>
            </div>
          </div>
          <table class="table table-hover align-middle mt-4">
            <thead>
              <tr>
                <th>Subject</th>
                <th>Correct</th>
                <th>Total</th>
                <th>Accuracy (%)</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="(stat, subject) in summary.subject_stats" :key="subject">
                <td>{{ subject }}</td>
                <td>{{ stat.correct }}</td>
                <td>{{ stat.total }}</td>
                <td>{{ stat.total ? ((stat.correct / stat.total) * 100).toFixed(1) : 0 }}</td>
              </tr>
            </tbody>
          </table>
        </div>
        <div v-else class="text-center text-muted">No quiz attempts yet.</div>
      </div>
    </main>
  </div>
</template>

<script setup>
import { ref, onMounted, nextTick } from 'vue'
import { useRouter } from 'vue-router'
import Chart from 'chart.js/auto'

const router = useRouter()
const userFullName = ref('')
const summary = ref({
  total_attempted: 0,
  total_quizzes: 0,
  total_correct: 0,
  total_questions_attempted: 0,
  subject_stats: {},
  month_counts: {}
})
const navItems = [
  { path: '/dashboard', label: 'Home' },
  { path: '/profile', label: 'Profile' },
  { path: '/scores', label: 'Scores' },
  { path: '/summary', label: 'Summary' }
]

onMounted(async () => {
  const token = localStorage.getItem('authToken')
  if (!token) {
    router.push('/login')
    return
  }
  // Fetch user profile for name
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
  // Fetch summary data
  const summaryRes = await fetch('http://localhost:5000/api/user_summary', {
    headers: {
      'Content-Type': 'application/json',
      'Authentication-Token': token
    }
  })
  if (summaryRes.ok) {
    summary.value = await summaryRes.json()
    await nextTick()
    renderBarChart()
    renderPieChart()
  }
})

function renderBarChart() {
  const stats = summary.value.subject_stats || {}
  if (!Object.keys(stats).length) return
  const ctx = document.getElementById('userBarChart')
  if (!ctx) return
  if (window._userBarChart) window._userBarChart.destroy()
  window._userBarChart = new Chart(ctx, {
    type: 'bar',
    data: {
      labels: Object.keys(stats),
      datasets: [
        {
          label: 'Correct',
          data: Object.values(stats).map(s => s.correct),
          backgroundColor: '#5dade2',
          //barPercentage: 0.5,
          //categoryPercentage: 0.5
        },
        {
          label: 'Total',
          data: Object.values(stats).map(s => s.total),
          backgroundColor: '#d5dbdb',
          //barPercentage: 0.5,
          //categoryPercentage: 0.5
        }
      ]
    },
    options: {
      responsive: true,
      plugins: { legend: { position: 'top' } },
      scales: { y: { beginAtZero: true } }
    }
  })
}

function renderPieChart() {
  const months = summary.value.month_counts || {}
  if (!Object.keys(months).length) return
  const ctx = document.getElementById('userPieChart')
  if (!ctx) return
  if (window._userPieChart) window._userPieChart.destroy()
  window._userPieChart = new Chart(ctx, {
    type: 'pie',
    data: {
      labels: Object.keys(months),
      datasets: [
        {
          label: 'Quizzes Attempted',
          data: Object.values(months),
          backgroundColor: [
            '#5dade2', '#f7b731', '#e17055', '#00b894', '#fd79a8', '#636e72',
            '#6c5ce7', '#00bcd4', '#fab1a0', '#2ecc71'
          ]
        }
      ]
    },
    options: { responsive: true, plugins: { legend: { position: 'top' } } }
  })
}

function go(path) { router.push(path) }
function isActive(path) { return router.currentRoute.value.path === path }
function logout() { localStorage.clear(); router.push('/login') }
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
.summary-metric {
  background: rgba(255,255,255,0.7);
  border-radius: 12px;
  padding: 1.2em 0.5em;
  margin-bottom: 1em;
}
.summary-value {
  font-size: 2.2rem;
  font-weight: 700;
  color: #2471a3;
}
.summary-label {
  font-size: 1.1rem;
  color: #566573;
}
.table {
  background: rgba(255,255,255,0.9);
  border-radius: 12px;
}
</style>
