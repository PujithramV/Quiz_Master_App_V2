<template>
  <div class="admin-dashboard d-flex min-vh-100" style="background: #f3f7fa;">
    <AdminSidebar />

    <main class="flex-grow-1 p-4" style="background: #f3f7fa;">
      <h1 class="mb-4">Chapter: {{ chapterName }}</h1>
      <div class="card glass shadow-sm p-3">
        <h5 class="mb-3">Quizzes</h5>
        <table class="table table-hover align-middle">
          <thead>
            <tr>
              <th class="fw-bold">Quiz ID</th>
              <th class="fw-bold">Quiz Name</th>
              <th class="fw-bold">Date</th>
              <th class="fw-bold">Time</th>
              <th class="fw-bold">Duration</th>
              <th class="fw-bold">Operation</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="quiz in quizzes" :key="quiz.qz_id">
              <td>{{ quiz.qz_id }}</td>
              <td>{{ quiz.qz_name }}</td>
              <td>{{ quiz.date }}</td>
              <td>
                {{ quiz.start_time ? quiz.start_time.slice(11, 16) : '' }}
                -
                {{ quiz.end_time ? quiz.end_time.slice(11, 16) : '' }}
              </td>
              <td>{{ quiz.time_dur }}</td>
              <td>
                <button class="btn btn-sm btn-outline-success me-1" @click="openQuiz(quiz.qz_id)">Open</button>
                <button class="btn btn-sm btn-outline-info me-1" @click="editQuiz(quiz.qz_id)">Edit</button>
                <button class="btn btn-sm btn-outline-danger" @click="deleteQuiz(quiz.qz_id)">Delete</button>
              </td>
            </tr>
          </tbody>
        </table>
        <div class="mt-3 d-flex gap-2">
          <button class="btn btn-outline-primary" @click="addQuiz">New Quiz</button>
          <button class="btn btn-outline-secondary" @click="goBack">Back</button>
        </div>
      </div>
    </main>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import AdminSidebar from '@/components/AdminSidebar.vue'

const router = useRouter()
const route = useRoute()
const quizzes = ref([])
const chapterName = ref('')
const subjectId = ref(null)

onMounted(async () => {
  const token = localStorage.getItem('authToken')
  if (!token) {
    router.push('/login')
    return
  }
  // Fetch chapter details for display
  const chapterRes = await fetch(`http://localhost:5000/api/chapters/${route.params.chapId}`, {
    headers: {
      'Content-Type': 'application/json',
      'Authentication-Token': token
    }
  })
  if (chapterRes.ok) {
    const chapter = await chapterRes.json()
    chapterName.value = chapter.chap_name
    subjectId.value = chapter.subject_id
  }
  // Fetch all quizzes and filter by chapter ID
  const response = await fetch('http://localhost:5000/api/quizzes', {
    headers: {
      'Content-Type': 'application/json',
      'Authentication-Token': token
    }
  })
  if (response.ok) {
    const allQuizzes = await response.json()
    quizzes.value = allQuizzes.filter(
      q => q.ch_id === Number(route.params.chapId)
    )
  } else {
    quizzes.value = []
  }
})

function addQuiz() {
  router.push(`/admin/chapter/${route.params.chapId}/new_quiz`)
}
function openQuiz(qzId) {
  router.push(`/admin/quiz/${qzId}`)
}
function editQuiz(qzId) {
  router.push(`/admin/chapter/${route.params.chapId}/edit_quiz/${qzId}`)
}
async function deleteQuiz(qzId) {
  if (!confirm('Are you sure you want to delete this quiz?')) return
  const token = localStorage.getItem('authToken')
  const response = await fetch(`http://localhost:5000/api/quizzes/${qzId}`, {
    method: 'DELETE',
    headers: {
      'Content-Type': 'application/json',
      'Authentication-Token': token
    }
  })
  if (response.ok) {
    quizzes.value = quizzes.value.filter(q => q.qz_id !== qzId)
    alert('Quiz deleted successfully!')
  } else {
    alert('Failed to delete quiz.')
  }
}
function goBack() {
  if (subjectId.value) {
    router.push(`/admin/subject/${subjectId.value}`)
  }
}
</script>

<style scoped>
.admin-dashboard {
  min-height: 100vh;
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
</style>
