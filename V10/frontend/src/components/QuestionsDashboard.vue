<template>
  <div class="admin-dashboard d-flex min-vh-100" style="background: #f3f7fa;">
    <AdminSidebar />

    <main class="flex-grow-1 p-4" style="background: #f3f7fa;">
      <h1 class="mb-4">Quiz: {{ quizName }}</h1>
      <div class="card glass shadow-sm p-3">
        <h5 class="mb-3">Questions</h5>
        <table class="table table-hover align-middle">
          <thead>
            <tr>
              <th class="fw-bold">Q#</th>
              <th class="fw-bold">Question Statement</th>
              <th class="fw-bold">Operation</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="(question, idx) in questions" :key="question.ques_id">
              <td>{{ idx + 1 }}</td>
              <td>{{ question.ques_stat }}</td>
              <td>
                <button class="btn btn-sm btn-outline-success me-1" @click="openQuestion(question.ques_id)">Open</button>
                <button class="btn btn-sm btn-outline-info me-1" @click="editQuestion(question.ques_id)">Edit</button>
                <button class="btn btn-sm btn-outline-danger" @click="deleteQuestion(question.ques_id)">Delete</button>
              </td>
            </tr>
          </tbody>
        </table>
        <div class="mt-3 d-flex gap-2">
          <button class="btn btn-outline-primary" @click="addQuestion">New Question</button>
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
const quizName = ref('')
const questions = ref([])
const chapId = ref(null)

onMounted(async () => {
  const token = localStorage.getItem('authToken')
  if (!token) {
    router.push('/login')
    return
  }
  // Fetch quiz details for name and chapter ID
  const quizRes = await fetch(`http://localhost:5000/api/quizzes/${route.params.qzId}`, {
    headers: {
      'Content-Type': 'application/json',
      'Authentication-Token': token
    }
  })
  if (quizRes.ok) {
    const quiz = await quizRes.json()
    quizName.value = quiz.qz_name
    chapId.value = quiz.ch_id
  }
  // Fetch all questions and filter by quiz_id
  const response = await fetch('http://localhost:5000/api/questions', {
    headers: {
      'Content-Type': 'application/json',
      'Authentication-Token': token
    }
  })
  if (response.ok) {
    const allQuestions = await response.json()
    questions.value = allQuestions.filter(
      q => q.quiz_id === Number(route.params.qzId)
    )
  } else {
    questions.value = []
  }
})




function addQuestion() {
  router.push(`/admin/quiz/${route.params.qzId}/new_question`)
}
function openQuestion(qId) {
  router.push(`/admin/question/${qId}`)
}
function editQuestion(qId) {
  router.push(`/admin/quiz/${route.params.qzId}/edit_question/${qId}`)
}
async function deleteQuestion(qId) {
  if (!confirm('Are you sure you want to delete this question?')) return
  const token = localStorage.getItem('authToken')
  try {
    const response = await fetch(`http://localhost:5000/api/questions/${qId}`, {
      method: 'DELETE',
      headers: {
        'Content-Type': 'application/json',
        'Authentication-Token': token
      }
    })
    if (response.ok) {
      // Use ques_id to match backend field
      questions.value = questions.value.filter(q => q.ques_id !== qId)
      alert('Question deleted successfully!')
    } else {
      alert('Failed to delete question.')
    }
  } catch {
    alert('Network error.')
  }
}

function goBack() {
  // Use the chapter ID from the loaded quiz to go back to quizzes dashboard
  if (chapId.value) {
    router.push(`/admin/chapter/${chapId.value}`)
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
