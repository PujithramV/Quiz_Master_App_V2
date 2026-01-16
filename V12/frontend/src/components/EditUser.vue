<template>
  <div class="d-flex justify-content-center align-items-center" style="min-height: 100vh; background: #f3f7fa;">
    <div class="card glass shadow p-4" style="max-width: 400px; width: 100%;">
      <h2 class="mb-4 text-center">Edit User</h2>
      <form @submit.prevent="updateUser">
        <div class="mb-3">
          <label class="form-label">Full Name</label>
          <input v-model="fullName" class="form-control" required placeholder="Enter full name" />
        </div>
        <div class="mb-3">
          <label class="form-label">Stream</label>
          <select class="form-select" v-model="stream" required>
            <option value="" disabled>Select Stream</option>
            <option v-for="s in streams" :key="s" :value="s">{{ s }}</option>
          </select>
        </div>
        <div class="mb-3">
          <label class="form-label">Date of Birth</label>
          <input v-model="dob" type="date" class="form-control" required />
        </div>
        <div class="mb-3">
          <label class="form-label">Email address</label>
          <input v-model="email" type="email" class="form-control" required placeholder="Enter email" />
        </div>
        <div class="mb-3">
          <label class="form-label">New Password (leave blank to keep unchanged)</label>
          <input v-model="password" type="password" class="form-control" minlength="8" maxlength="20" placeholder="Set new password" autocomplete="new-password" />
          <div class="form-text">
            Password must be 8-20 characters long, contain letters and numbers, and no spaces or special characters.
          </div>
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
import { useRoute, useRouter } from 'vue-router'

const route = useRoute()
const router = useRouter()
const fullName = ref('')
const stream = ref('')
const dob = ref('')
const email = ref('')
const password = ref('')
const message = ref('')

const streams = ['PCM-CS', 'PCM-B', 'PCB-IP']

onMounted(async () => {
  const token = localStorage.getItem('authToken')
  try {
    const response = await fetch(`http://localhost:5000/api/users/${route.params.id}`, {
      headers: {
        'Content-Type': 'application/json',
        'Authentication-Token': token
      }
    })
    if (response.ok) {
      const user = await response.json()
      fullName.value = user.full_name
      stream.value = user.stream
      dob.value = user.DOB  // Should be YYYY-MM-DD format
      email.value = user.email
    } else {
      message.value = 'Failed to load user data.'
    }
  } catch {
    message.value = 'Network error.'
  }
})

async function updateUser() {
  const token = localStorage.getItem('authToken')
  // Prepare the payload
  const payload = {
    full_name: fullName.value,
    stream: stream.value,
    DOB: dob.value,
    email: email.value
  }
  // Only include password if it's set
  if (password.value) {
    payload.password = password.value
  }
  try {
    const response = await fetch(`http://localhost:5000/api/users/${route.params.id}`, {
      method: 'PUT',
      headers: {
        'Content-Type': 'application/json',
        'Authentication-Token': token
      },
      body: JSON.stringify(payload)
    })
    const data = await response.json()
    if (response.ok) {
      message.value = 'User updated successfully!'
      setTimeout(() => router.push('/admin/users'), 1000)
    } else {
      message.value = data.message || data.error || 'Failed to update user.'
    }
  } catch {
    message.value = 'Network error.'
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
