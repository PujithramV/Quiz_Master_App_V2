<template>
  <div class="d-flex justify-content-center align-items-center" style="min-height: 100vh; background: #f3f7fa;">
    <div class="card glass shadow p-4" style="max-width: 400px; width: 100%;">
      <h2 class="mb-4 text-center">Add Subject</h2>
      <form @submit.prevent="addSubject">
        <div class="mb-3">
          <label class="form-label">Subject Name</label>
          <input v-model="name" class="form-control" required placeholder="Enter Subject Name" />
        </div>
        <div class="mb-3">
          <label class="form-label">Subject Description</label>
          <input v-model="description" class="form-control" placeholder="Enter Subject Description" />
        </div>
        <div class="d-flex gap-3 justify-content-center mt-4">
          <button type="submit" class="btn btn-primary px-4">Add</button>
          <button type="button" class="btn btn-outline-secondary px-4" @click="goBack">Cancel</button>
        </div>
        <div v-if="message" class="mt-3 alert alert-info text-center">{{ message }}</div>
      </form>
    </div>
  </div>
</template>


<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'

const name = ref('')
const description = ref('')
const message = ref('')
const router = useRouter()

async function addSubject() {
  const token = localStorage.getItem('authToken')
  if (!token) {
    router.push('/login')
    return
  }
  try {
    const response = await fetch('http://localhost:5000/api/subjects', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authentication-Token': token
      },
      body: JSON.stringify({
        sub_name: name.value,      // <-- use sub_name
        sub_about: description.value // <-- use sub_about
      })
    })
    const data = await response.json()
    if (response.ok) {
      message.value = 'Subject added successfully!'
      setTimeout(() => router.push('/admin'), 1000)
    } else {
      message.value = data.error || 'Failed to add subject.'
    }
  } catch {
    message.value = 'Network error.'
  }
}


function goBack() {
  router.push('/admin')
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
