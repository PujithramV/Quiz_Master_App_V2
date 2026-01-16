<template>
  <div class="admin-dashboard d-flex min-vh-100" style="background: #f3f7fa;">
    <!-- Reusable Admin Sidebar -->
    <AdminSidebar />

    <main class="flex-grow-1 p-4" style="background: #f3f7fa;">
      <h1 class="mb-4">Subject: {{ subjectName }}</h1>
      <div class="card glass shadow-sm p-3">
        <h5 class="mb-3">Chapters</h5>
        <table class="table table-hover align-middle">
          <thead>
            <tr>
              <th class="fw-bold">Chapter Code</th>
              <th class="fw-bold">Chapter Name</th>
              <th class="fw-bold">About</th>
              <th class="fw-bold">Operation</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="chapter in chapters" :key="chapter.chap_id">
              <td>{{ chapter.chap_id }}</td>
              <td>{{ chapter.chap_name }}</td>
              <td>{{ chapter.chap_about }}</td>
              <td>
                <button class="btn btn-sm btn-outline-success me-1" @click="openChapter(chapter.chap_id)">Open</button>
                <button class="btn btn-sm btn-outline-info me-1" @click="editChapter(chapter.chap_id)">Edit</button>
                <button class="btn btn-sm btn-outline-danger" @click="deleteChapter(chapter.chap_id)">Delete</button>
              </td>
            </tr>
          </tbody>
        </table>
        <div class="mt-3 d-flex gap-2">
          <button class="btn btn-outline-primary" @click="addChapter">New Chapter</button>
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
const chapters = ref([])
const subjectName = ref('')

onMounted(async () => {
  const token = localStorage.getItem('authToken')
  if (!token) {
    router.push('/login')
    return
  }
  // Fetch subject details (for display)
  const subjectRes = await fetch(`http://localhost:5000/api/subjects/${route.params.id}`, {
    headers: {
      'Content-Type': 'application/json',
      'Authentication-Token': token
    }
  })
  if (subjectRes.ok) {
    const subj = await subjectRes.json()
    subjectName.value = subj.sub_name
  }
  // Fetch all chapters and filter by subject_id
  const response = await fetch('http://localhost:5000/api/chapters', {
    headers: {
      'Content-Type': 'application/json',
      'Authentication-Token': token
    }
  })
  if (response.ok) {
    const allChapters = await response.json()
    chapters.value = allChapters.filter(
      c => c.subject_id === Number(route.params.id)
    )
  } else {
    chapters.value = []
  }
})

function addChapter() {
  router.push(`/admin/subject/${route.params.id}/new_chapter`)
}
function editChapter(chapId) {
  router.push(`/admin/subject/${route.params.id}/edit_chapter/${chapId}`)
}
function goBack() {
  router.push('/admin')
}
function openChapter(chapId) {
  router.push(`/admin/chapter/${chapId}`);
}


async function deleteChapter(chapId) {
  if (!confirm('Are you sure you want to delete this chapter?')) return
  const token = localStorage.getItem('authToken')
  const response = await fetch(`http://localhost:5000/api/chapters/${chapId}`, {
    method: 'DELETE',
    headers: {
      'Content-Type': 'application/json',
      'Authentication-Token': token
    }
  })
  if (response.ok) {
    chapters.value = chapters.value.filter(c => c.chap_id !== chapId)
    alert('Chapter deleted successfully!')
  } else {
    alert('Failed to delete chapter.')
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
