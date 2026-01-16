<template>
  <div class="d-flex justify-content-center align-items-center" style="min-height: 100vh; background: #f3f7fa;">
    <div class="card glass shadow p-4" style="max-width: 400px; width: 100%;">
      <h2 class="mb-4 text-center">Edit Chapter</h2>
      <form @submit.prevent="updateChapter">
        <div class="mb-3">
          <label class="form-label">Chapter Name</label>
          <input v-model="name" class="form-control" required placeholder="Enter Chapter Name" />
        </div>
        <div class="mb-3">
          <label class="form-label">Chapter Description</label>
          <input v-model="about" class="form-control" placeholder="Enter Chapter Description" />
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
    const response = await fetch(`http://localhost:5000/api/chapters/${route.params.chapId}`, {
      headers: {
        'Content-Type': 'application/json',
        'Authentication-Token': token
      }
    })
    if (response.ok) {
      const data = await response.json()
      name.value = data.chap_name
      about.value = data.chap_about
    } else {
      message.value = 'Failed to load chapter data.'
    }
  } catch {
    message.value = 'Network error.'
  }
})

async function updateChapter() {
  const token = localStorage.getItem('authToken')
  if (!token) {
    router.push('/login')
    return
  }
  try {
    const response = await fetch(`http://localhost:5000/api/chapters/${route.params.chapId}`, {
      method: 'PUT',
      headers: {
        'Content-Type': 'application/json',
        'Authentication-Token': token
      },
      body: JSON.stringify({
        chap_name: name.value,
        chap_about: about.value,
        subject_id: Number(route.params.id)
      })
    })
    const data = await response.json()
    if (response.ok) {
      message.value = 'Chapter updated successfully!'
      setTimeout(() => router.push(`/admin/subject/${route.params.id}`), 1000)
    } else {
      message.value = data.message || data.error || 'Failed to update chapter.'
    }
  } catch {
    message.value = 'Network error.'
  }
}

function goBack() {
  router.push(`/admin/subject/${route.params.id}`)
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
