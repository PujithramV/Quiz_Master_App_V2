<template>
  <div class="admin-dashboard d-flex min-vh-100" style="background: #f3f7fa;">
    <AdminSidebar />
    <main class="flex-grow-1 p-4" style="background: #f3f7fa;">
      <h1 class="mb-4">All Quizzes</h1>
      <div class="card glass shadow-sm p-3">
        <div class="d-flex justify-content-between align-items-center mb-3">
          <h5 class="mb-0">Quizzes</h5>
        </div>
        <table class="table table-hover align-middle">
          <thead>
            <tr>
              <th class="fw-bold">Quiz ID</th>
              <th class="fw-bold">Quiz Name</th>
              <th class="fw-bold">Chapter Name</th>
              <th class="fw-bold">Subject Name</th>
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
              <td>{{ quiz.chapter }}</td>
              <td>{{ quiz.subject }}</td>
              <td>{{ quiz.date }}</td>
              <td>
                {{ quiz.start_time ? quiz.start_time.slice(11, 16) : '' }}
                -
                {{ quiz.end_time ? quiz.end_time.slice(11, 16) : '' }}
              </td>
              <td>{{ quiz.time_dur }}</td>
              <td>
                <div class="d-flex gap-2">
                  <button class="btn btn-outline-primary btn-sm" @click="openQuiz(quiz.qz_id)">
                    <i class="bi bi-box-arrow-up-right"></i> Open
                  </button>
                  <button class="btn btn-outline-secondary btn-sm" @click="editQuiz(quiz.qz_id)">
                    <i class="bi bi-pencil-square"></i> Edit
                  </button>
                  <button class="btn btn-outline-danger btn-sm" @click="deleteQuiz(quiz.qz_id)">
                    <i class="bi bi-trash"></i> Delete
                  </button>
                </div>
              </td>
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
import AdminSidebar from '@/components/AdminSidebar.vue'
import { useRouter } from 'vue-router'

const router = useRouter()
const quizzes = ref([])
const message = ref('')

onMounted(async () => {
  const token = localStorage.getItem('authToken')
  try {
    const response = await fetch('http://localhost:5000/api/quizzes', {
      headers: {
        'Content-Type': 'application/json',
        'Authentication-Token': token
      }
    })
    if (response.ok) {
      quizzes.value = await response.json()
    } else {
      quizzes.value = []
      message.value = 'Failed to load quizzes.'
    }
  } catch {
    quizzes.value = []
    message.value = 'Network error.'
  }
})


function openQuiz(qzId) {
  router.push(`/admin/quiz/${qzId}`)
}

function editQuiz(qzId) {
  // Fetching quiz to get ch_id, then routing toEdit Page
  fetch(`http://localhost:5000/api/quizzes/${qzId}`, {
    headers: {
      'Content-Type': 'application/json',
      'Authentication-Token': localStorage.getItem('authToken')
    }
  })
    .then(res => res.json())
    .then(quiz => {
      // Routing to the contextual edit page
      router.push(`/admin/chapter/${quiz.ch_id}/edit_quiz/${qzId}`)
    })
}


async function deleteQuiz(qzId) {
  if (!confirm('Are you sure you want to delete this quiz?')) return
  const token = localStorage.getItem('authToken')
  try {
    const response = await fetch(`http://localhost:5000/api/quizzes/${qzId}`, {
      method: 'DELETE',
      headers: {
        'Content-Type': 'application/json',
        'Authentication-Token': token
      }
    })
    if (response.ok) {
      quizzes.value = quizzes.value.filter(q => q.qz_id !== qzId)
      message.value = 'Quiz deleted successfully!'
      setTimeout(() => { message.value = '' }, 2000)
    } else {
      message.value = 'Failed to delete quiz.'
      setTimeout(() => { message.value = '' }, 2000)
    }
  } catch {
    message.value = 'Network error.'
    setTimeout(() => { message.value = '' }, 2000)
  }
}
</script>
