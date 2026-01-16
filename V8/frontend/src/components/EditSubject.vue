<template>
  <div class="d-flex justify-content-center align-items-center" style="min-height: 100vh; background: #f3f7fa;">
    <div class="card glass shadow p-4" style="max-width: 400px; width: 100%;">
      <h2 class="mb-4 text-center">Edit Subject</h2>
      <form @submit.prevent="updateSubject">
        <div class="mb-3">
          <label class="form-label">Subject Name</label>
          <input v-model="name" class="form-control" required placeholder="Enter Subject Name" />
        </div>
        <div class="mb-3">
          <label class="form-label">Subject Description</label>
          <input v-model="about" class="form-control" placeholder="Enter Subject Description" />
        </div>
        <div class="d-flex gap-3 justify-content-center mt-4">
          <button type="submit" class="btn btn-primary px-4">Update</button>
          <button type="button" class="btn btn-outline-secondary px-4" @click="goBack">Cancel</button>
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
const name = ref('')
const about = ref('')
const message = ref('')

onMounted(async () => {
  const token = localStorage.getItem('authToken')
  if (!token) {
    router.push('/login')
    return
  }
  try {
    const response = await fetch(`http://localhost:5000/api/subjects/${route.params.id}`, {
      headers: {
        'Content-Type': 'application/json',
        'Authentication-Token': token
      }
    })
    if (response.ok) {
      const data = await response.json()
      name.value = data.sub_name
      about.value = data.sub_about
    } else {
      message.value = 'Failed to load subject data.'
    }
  } catch {
    message.value = 'Network error.'
  }
})

async function updateSubject() {
  const token = localStorage.getItem('authToken')
  if (!token) {
    router.push('/login')
    return
  }
  try {
    const response = await fetch(`http://localhost:5000/api/subjects/${route.params.id}`, {
      method: 'PUT',
      headers: {
        'Content-Type': 'application/json',
        'Authentication-Token': token
      },
      body: JSON.stringify({
        sub_name: name.value,
        sub_about: about.value
      })
    })
    const data = await response.json()
    if (response.ok) {
      message.value = 'Subject updated successfully!'
      setTimeout(() => router.push('/admin'), 1000)
    } else {
      message.value = data.error || 'Failed to update subject.'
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
