<template>
  <div class="d-flex justify-content-center align-items-center" style="min-height: 100vh; background: #f3f7fa;">
    <div class="card glass shadow p-4" style="max-width: 450px; width: 100%;">
      <h2 class="mb-4 text-center">Add Quiz</h2>
      <form @submit.prevent="addQuiz">
        <div class="mb-3">
          <label class="form-label">Quiz Name</label>
          <input v-model="name" class="form-control" required placeholder="Enter Quiz Name" />
        </div>
        <div class="mb-3">
          <label class="form-label">Quiz Date</label>
          <input type="date" v-model="date" class="form-control" required />
        </div>
        <div class="mb-3">
          <label class="form-label">Start Time</label>
          <input type="time" v-model="startTime" class="form-control" required />
        </div>
        <div class="mb-3">
          <label class="form-label">End Time</label>
          <input type="time" v-model="endTime" class="form-control" required />
        </div>
        <div class="mb-3">
          <label class="form-label">Duration (minutes)</label>
          <input type="number" v-model="duration" class="form-control" required min="1" placeholder="Duration in minutes" />
        </div>
        <div class="d-flex gap-3 justify-content-center mt-4">
          <button type="submit" class="btn btn-primary px-4">Add</button>
          <button type="button" class="btn btn-outline-secondary px-4" @click="goBack">Back</button>
        </div>
        <div v-if="message" class="mt-3 alert alert-info text-center">{{ message }}</div>
      </form>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter, useRoute } from 'vue-router'

const router = useRouter()
const route = useRoute()
const name = ref('')
const date = ref('')
const startTime = ref('')
const endTime = ref('')
const duration = ref('')
const message = ref('')

// Helper to combine date and time to ISO string
function combineToISO(dateStr, timeStr) {
  // If either is missing, return empty string
  if (!dateStr || !timeStr) return ''
  // Pad time to HH:MM:SS if needed
  const timeFull = timeStr.length === 5 ? `${timeStr}:00` : timeStr
  return `${dateStr}T${timeFull}`
}

async function addQuiz() {
  const token = localStorage.getItem('authToken')
  if (!token) {
    router.push('/login')
    return
  }
  // Combine date and time to ISO format
  const startISO = combineToISO(date.value, startTime.value)
  const endISO = combineToISO(date.value, endTime.value)
  try {
    const response = await fetch('http://localhost:5000/api/quizzes', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authentication-Token': token
      },
      body: JSON.stringify({
        qz_name: name.value,
        date: date.value,
        start_time: startISO,
        end_time: endISO,
        time_dur: duration.value,
        ch_id: Number(route.params.chapId)
      })
    })
    const data = await response.json()
    if (response.ok) {
      message.value = 'Quiz added successfully!'
      setTimeout(() => router.push(`/admin/chapter/${route.params.chapId}`), 1000)
    } else {
      message.value = data.message || data.error || 'Failed to add quiz.'
    }
  } catch {
    message.value = 'Network error.'
  }
}

function goBack() {
  router.push(`/admin/chapter/${route.params.chapId}`)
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
