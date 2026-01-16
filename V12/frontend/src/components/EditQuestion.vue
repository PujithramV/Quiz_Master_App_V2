<template>
  <div class="d-flex justify-content-center align-items-center" style="min-height: 100vh; background: #f3f7fa;">
    <div class="card glass shadow p-4" style="max-width: 500px; width: 100%;">
      <h2 class="mb-4 text-center">Edit Question</h2>
      <form @submit.prevent="updateQuestion">
        <div class="mb-3">
          <label class="form-label">Question Statement</label>
          <textarea v-model="statement" class="form-control" required placeholder="Enter the question"></textarea>
        </div>
        <div class="mb-3">
          <label class="form-label">Option (a)</label>
          <input v-model="opt1" class="form-control" required placeholder="Option A" />
        </div>
        <div class="mb-3">
          <label class="form-label">Option (b)</label>
          <input v-model="opt2" class="form-control" required placeholder="Option B" />
        </div>
        <div class="mb-3">
          <label class="form-label">Option (c)</label>
          <input v-model="opt3" class="form-control" required placeholder="Option C" />
        </div>
        <div class="mb-3">
          <label class="form-label">Option (d)</label>
          <input v-model="opt4" class="form-control" required placeholder="Option D" />
        </div>
        <div class="mb-3">
          <label class="form-label">Correct Option</label>
          <select v-model="correct" class="form-select" required>
            <option disabled value="">Select Correct Option</option>
            <option value="a">Option (a)</option>
            <option value="b">Option (b)</option>
            <option value="c">Option (c)</option>
            <option value="d">Option (d)</option>
          </select>
        </div>
        <div class="d-flex gap-3 justify-content-center mt-4">
          <button type="submit" class="btn btn-primary px-4">Update</button>
          <button type="button" class="btn btn-outline-secondary px-4" @click="goBack">Back</button>
        </div>
        <div v-if="message" class="mt-3 alert alert-info text-center">{{ message }}</div>
      </form>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter, useRoute } from 'vue-router'

const router = useRouter()
const route = useRoute()
const statement = ref('')
const opt1 = ref('')
const opt2 = ref('')
const opt3 = ref('')
const opt4 = ref('')
const correct = ref('')
const message = ref('')

onMounted(async () => {
  const token = localStorage.getItem('authToken')
  if (!token) {
    router.push('/login')
    return
  }
  try {
    const response = await fetch(`http://localhost:5000/api/questions/${route.params.qId}`, {
      headers: {
        'Content-Type': 'application/json',
        'Authentication-Token': token
      }
    })
    if (response.ok) {
      const question = await response.json()
      statement.value = question.ques_stat
      opt1.value = question.opt_1
      opt2.value = question.opt_2
      opt3.value = question.opt_3
      opt4.value = question.opt_4
      correct.value = question.opt_c
    } else {
      message.value = 'Failed to load question data.'
    }
  } catch {
    message.value = 'Network error.'
  }
})

async function updateQuestion() {
  const token = localStorage.getItem('authToken')
  if (!token) {
    router.push('/login')
    return
  }
  try {
    const response = await fetch(`http://localhost:5000/api/questions/${route.params.qId}`, {
      method: 'PUT',
      headers: {
        'Content-Type': 'application/json',
        'Authentication-Token': token
      },
      body: JSON.stringify({
        ques_stat: statement.value,
        opt_1: opt1.value,
        opt_2: opt2.value,
        opt_3: opt3.value,
        opt_4: opt4.value,
        opt_c: correct.value,
        quiz_id: Number(route.params.qzId)
      })
    })
    const data = await response.json()
    if (response.ok) {
      message.value = 'Question updated successfully!'
      setTimeout(() => router.push(`/admin/quiz/${route.params.qzId}`), 1000)
    } else {
      message.value = data.message || data.error || 'Failed to update question.'
    }
  } catch {
    message.value = 'Network error.'
  }
}

function goBack() {
  router.push(`/admin/quiz/${route.params.qzId}`)
}
</script>

<style scoped>
.glass {
  background: rgba(255, 255, 255, 0.25) !important;
  backdrop-filter: blur(16px) saturate(180%);
  -webkit-backdrop-filter: blur(16px) saturate(180%);
  border: 1.5px solid rgba(255, 255, 255, 0.3);
  border-radius: 24px;
}
.card {
  border-radius: 24px;
}
.form-label {
  font-weight: 500;
}
</style>
