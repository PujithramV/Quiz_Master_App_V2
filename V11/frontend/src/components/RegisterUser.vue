<template>
  <div class="d-flex justify-content-center align-items-center" style="min-height: 100vh; background: #f3f7fa;">
    <div class="card glass shadow p-4" style="max-width: 400px; width: 100%;">
      <h2 class="mb-4 text-center">Add New User</h2>
      <form @submit.prevent="handleRegister">
        <div class="mb-3">
          <label for="fullName" class="form-label">Full Name</label>
          <input
            id="fullName"
            type="text"
            class="form-control"
            v-model="fullName"
            required
            placeholder="Enter full name"
          />
        </div>
        <div class="mb-3">
          <label for="stream" class="form-label">Select Stream</label>
          <select id="stream" class="form-select" v-model="stream" required>
            <option value="" disabled>Select Stream</option>
            <option v-for="s in streams" :key="s" :value="s">{{ s }}</option>
          </select>
        </div>
        <div class="mb-3">
          <label class="form-label">Date of Birth</label>
          <div class="d-flex gap-2">
            <select class="form-select" v-model="dobDay" required style="width: 80px;">
              <option value="" disabled>Day</option>
              <option v-for="d in 31" :key="d" :value="d">{{ d }}</option>
            </select>
            <select class="form-select" v-model="dobMonth" required style="width: 120px;">
              <option value="" disabled>Month</option>
              <option v-for="(m, idx) in months" :key="m" :value="idx + 1">{{ m }}</option>
            </select>
            <select class="form-select" v-model="dobYear" required style="width: 100px;">
              <option value="" disabled>Year</option>
              <option v-for="y in years" :key="y" :value="y">{{ y }}</option>
            </select>
          </div>
        </div>
        <div class="mb-3">
          <label for="email" class="form-label">Email address</label>
          <input
            id="email"
            type="email"
            class="form-control"
            v-model="email"
            required
            autocomplete="email"
            placeholder="Enter email"
          />
        </div>
        <div class="mb-3">
          <label for="password" class="form-label">Password</label>
          <input
            id="password"
            type="password"
            class="form-control"
            v-model="password"
            required
            minlength="8"
            maxlength="20"
            placeholder="Set password"
          />
          <div class="form-text">
            Password must be 8-20 characters long, contain letters and numbers, and no spaces or special characters.
          </div>
        </div>
        <div class="mb-3">
          <label for="confirmPassword" class="form-label">Confirm Password</label>
          <input
            id="confirmPassword"
            type="password"
            class="form-control"
            v-model="confirmPassword"
            required
            placeholder="Confirm password"
          />
        </div>
        <div class="d-flex gap-3 justify-content-center">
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
import { useRouter } from 'vue-router'

const fullName = ref('')
const stream = ref('')
const dobDay = ref('')
const dobMonth = ref('')
const dobYear = ref('')
const email = ref('')
const password = ref('')
const confirmPassword = ref('')
const message = ref('')

const streams = ['PCM-CS', 'PCM-B', 'PCB-IP']
const months = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
const currentYear = new Date().getFullYear()
const years = Array.from({ length: 80 }, (_, i) => currentYear - i)

const router = useRouter()

function formatDOB(day, month, year) {
  const dd = String(day).padStart(2, '0')
  const mm = String(month).padStart(2, '0')
  return `${dd}-${mm}-${year}`
}

async function handleRegister() {
  if (password.value !== confirmPassword.value) {
    message.value = "Passwords do not match."
    return
  }
  if (!dobDay.value || !dobMonth.value || !dobYear.value) {
    message.value = "Please select a valid date of birth."
    return
  }
  const dob = formatDOB(dobDay.value, dobMonth.value, dobYear.value)
  try {
    const token = localStorage.getItem('authToken')
    const response = await fetch('http://localhost:5000/api/users', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authentication-Token': token
      },
      body: JSON.stringify({
        email: email.value,
        full_name: fullName.value,
        password: password.value,
        stream: stream.value,
        DOB: dob
      })
    })
    const data = await response.json()
    if (!response.ok) {
      message.value = data.message || 'Failed to add user.'
      return
    }
    message.value = 'User added successfully!'
    setTimeout(() => router.push('/admin/users'), 1000)
  } catch {
    message.value = 'Network error. Please try again.'
  }
}

function goBack() {
  router.push('/admin/users')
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
