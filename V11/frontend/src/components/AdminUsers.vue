<template>
  <div class="admin-dashboard d-flex min-vh-100" style="background: #f3f7fa;">
    <AdminSidebar />

    <main class="flex-grow-1 p-4" style="background: #f3f7fa;">
      <h1 class="mb-4">Users</h1>
      <div class="card glass shadow-sm p-3">
        <div class="d-flex justify-content-between align-items-center mb-3">
          <h5 class="mb-0">User List</h5>
          <button class="btn btn-outline-success" @click="addUser">New User</button>
        </div>
        <table class="table table-hover align-middle">
          <thead>
            <tr>
              <th class="fw-bold">ID</th>
              <th class="fw-bold">Email</th>
              <th class="fw-bold">Full Name</th>
              <th class="fw-bold">DOB</th>
              <th class="fw-bold">Stream</th>
              <th class="fw-bold">Operation</th>
            </tr>
          </thead>
          <tbody>
            <!-- Only non-admin users are shown -->
            <tr v-for="user in filteredUsers" :key="user.id">
              <td>{{ user.id }}</td>
              <td>{{ user.email }}</td>
              <td>{{ user.full_name }}</td>
              <td>{{ user.DOB }}</td>
              <td>{{ user.stream }}</td>
              <td>
                <button class="btn btn-sm btn-outline-info me-1" @click="editUser(user.id)">Edit</button>
                <button class="btn btn-sm btn-outline-danger" @click="deleteUser(user.id)">Delete</button>
              </td>
            </tr>
          </tbody>
        </table>
        <div v-if="message" class="alert alert-info text-center mt-3">{{ message }}</div>
      </div>
    </main>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import AdminSidebar from '@/components/AdminSidebar.vue'

const router = useRouter()
const users = ref([])
const message = ref('')

onMounted(async () => {
  await fetchUsers()
})

async function fetchUsers() {
  const token = localStorage.getItem('authToken')
  try {
    const response = await fetch('http://localhost:5000/api/users', {
      headers: {
        'Content-Type': 'application/json',
        'Authentication-Token': token
      }
    })
    if (response.ok) {
      users.value = await response.json()
    } else {
      users.value = []
      message.value = 'Failed to load users.'
    }
  } catch {
    users.value = []
    message.value = 'Network error.'
  }
}

// Computed property to filter out admin user(s)
const filteredUsers = computed(() =>
  users.value.filter(
    user =>
      // Hide users whose stream or role is 'admin', or whose email/username is 'admin'
      (user.stream && user.stream.toLowerCase() !== 'admin') &&
      (user.full_name && user.full_name.toLowerCase() !== 'administrator') &&
      (user.email && user.email.toLowerCase() !== 'admin@gmail.com')
  )
)

function addUser() {
  router.push('/admin/users/new')
}

function editUser(userId) {
  router.push(`/admin/users/edit/${userId}`)
}

async function deleteUser(userId) {
  if (!confirm('Are you sure you want to delete this user?')) return
  const token = localStorage.getItem('authToken')
  try {
    const response = await fetch(`http://localhost:5000/api/users/${userId}`, {
      method: 'DELETE',
      headers: {
        'Content-Type': 'application/json',
        'Authentication-Token': token
      }
    })
    if (response.ok) {
      users.value = users.value.filter(u => u.id !== userId)
      message.value = 'User deleted successfully!'
      // Hide the message after 2 seconds
      setTimeout(() => {
        message.value = ''
      }, 2000)
    } else {
      message.value = 'Failed to delete user.'
      setTimeout(() => {
        message.value = ''
      }, 2000)
    }
  } catch {
    message.value = 'Network error.'
    setTimeout(() => {
      message.value = ''
    }, 2000)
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
