<template>
  <div class="d-flex justify-content-center align-items-center" style="min-height: 100vh; background: #f3f7fa;">
    <div class="card glass shadow p-4" style="max-width: 400px; width: 100%;">
      <h2 class="mb-4 text-center">Forgot Password</h2>
      <form @submit.prevent="handleForgotPassword">
        <div class="mb-3">
          <label for="email" class="form-label">Email address</label>
          <input
            id="email"
            type="email"
            class="form-control"
            v-model="email"
            required
            autocomplete="email"
            placeholder="Enter your registered email"
          />
        </div>
        <div class="mb-3">
          <label for="password" class="form-label">New Password</label>
          <input
            id="password"
            type="password"
            class="form-control"
            v-model="password"
            required
            minlength="8"
            maxlength="20"
            placeholder="Enter new password"
          />
        </div>
        <div class="mb-3">
          <label for="confirmPassword" class="form-label">Confirm New Password</label>
          <input
            id="confirmPassword"
            type="password"
            class="form-control"
            v-model="confirmPassword"
            required
            placeholder="Confirm new password"
          />
        </div>
        <div class="d-flex gap-3 justify-content-center">
          <button type="submit" class="btn btn-primary px-4">Reset Password</button>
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

const email = ref('')
const password = ref('')
const confirmPassword = ref('')
const message = ref('')
const router = useRouter()

async function handleForgotPassword() {
  if (password.value !== confirmPassword.value) {
    message.value = "Passwords do not match."
    return
  }
  try {
    const response = await fetch('http://localhost:5000/api/forgot_password', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        email: email.value,
        password: password.value
      })
    })
    const data = await response.json()
    if (response.ok) {
      message.value = 'Password reset successful! You can now log in.'
      setTimeout(() => router.push('/login'), 1500)
    } else {
      message.value = data.message || 'Failed to reset password. Enter correct email'
    }
  } catch {
    message.value = 'Network error. Please try again.'
  }
}

function goBack() {
  router.push('/login')
}
</script>

<style scoped>
.glass {
  background: rgba(255, 255, 255, 0.25) !important;
  backdrop-filter: blur(16px) saturate(180%);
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
