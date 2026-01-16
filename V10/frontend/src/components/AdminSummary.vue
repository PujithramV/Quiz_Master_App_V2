<template>
  <div class="admin-dashboard d-flex min-vh-100" style="background: #f3f7fa;">
    <!-- Sidebar -->
    <aside class="sidebar bg-white border-end p-3" style="width: 220px;">
      <div class="mb-4 text-center">
        <span class="fs-4 fw-bold">Admin Panel</span>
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
      <h1 class="mb-4">Admin Summary</h1>
      <div class="card glass shadow-sm p-4">
        <div class="row mb-4">
          <div class="col-md-3 col-6 text-center">
            <div class="summary-metric">
              <div class="summary-value">{{ summary.total_users }}</div>
              <div class="summary-label">Users</div>
            </div>
          </div>
          <div class="col-md-3 col-6 text-center">
            <div class="summary-metric">
              <div class="summary-value">{{ summary.total_quizzes }}</div>
              <div class="summary-label">Quizzes</div>
            </div>
          </div>
          <div class="col-md-3 col-6 text-center">
            <div class="summary-metric">
              <div class="summary-value">{{ summary.total_questions }}</div>
              <div class="summary-label">Questions</div>
            </div>
          </div>
          <div class="col-md-3 col-6 text-center">
            <div class="summary-metric">
              <div class="summary-value">{{ summary.total_attempts }}</div>
              <div class="summary-label">Quiz Attempts</div>
            </div>
          </div>
        </div>
        <h5 class="mb-4">Quiz Performance Overview</h5>
        <div v-if="summary.quiz_scores && summary.quiz_scores.length">
          <div class="row">
            <div class="col-lg-7 mb-4 mb-lg-0">
              <canvas id="adminBarChart" height="120"></canvas>
            </div>
            <div class="col-lg-3" style="margin-left: 130px;">
              <canvas id="adminPieChart" height="120"></canvas>
            </div>
          </div>
          <table class="table table-hover align-middle mt-4">
            <thead>
              <tr>
                <th>Quiz</th>
                <th>Avg. Score</th>
                <th>Total Questions</th>
                <th>Attempts</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="row in summary.quiz_scores" :key="row.quiz_name">
                <td>{{ row.quiz_name }}</td>
                <td>{{ row.avg_score }}</td>
                <td>{{ row.total_questions }}</td>
                <td>{{ row.attempts }}</td>
              </tr>
            </tbody>
          </table>
        </div>
        <div v-else class="text-center text-muted">No quiz data yet.</div>
      </div>
    </main>
  </div>
</template>

<script setup>
import { ref, onMounted, nextTick } from 'vue'
import { useRouter } from 'vue-router'
import Chart from 'chart.js/auto'

const router = useRouter()
const summary = ref({
  total_users: 0,
  total_quizzes: 0,
  total_questions: 0,
  total_attempts: 0,
  quiz_scores: []
})
const navItems = [
  { path: '/admin', label: 'Home' },
  { path: '/admin/users', label: 'Users' },
  { path: '/admin/quizzes', label: 'Quizzes' },
  { path: '/admin/summary', label: 'Summary' }
]

onMounted(async () => {
  const token = localStorage.getItem('authToken')
  if (!token) {
    router.push('/login')
    return
  }
  const summaryRes = await fetch('http://localhost:5000/api/admin_summary', {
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
  if (!summary.value.quiz_scores.length) return
  const ctx = document.getElementById('adminBarChart')
  if (!ctx) return
  if (window._adminBarChart) window._adminBarChart.destroy()
  window._adminBarChart = new Chart(ctx, {
    type: 'bar',
    data: {
      labels: summary.value.quiz_scores.map(row => row.quiz_name),
      datasets: [
        {
          label: 'Avg. Score',
          data: summary.value.quiz_scores.map(row => row.avg_score),
          backgroundColor: '#5dade2'
        },
        {
          label: 'Total Questions',
          data: summary.value.quiz_scores.map(row => row.total_questions),
          backgroundColor: '#d5dbdb'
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
  if (!summary.value.quiz_scores.length) return
  const ctx = document.getElementById('adminPieChart')
  if (!ctx) return
  if (window._adminPieChart) window._adminPieChart.destroy()
  window._adminPieChart = new Chart(ctx, {
    type: 'pie',
    data: {
      labels: summary.value.quiz_scores.map(row => row.quiz_name),
      datasets: [
        {
          label: 'Quiz Attempts',
          data: summary.value.quiz_scores.map(row => row.attempts),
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
.admin-dashboard {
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
