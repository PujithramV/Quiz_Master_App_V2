<template>
  <div class="user-dashboard d-flex min-vh-100" style="background: #f3f7fa;">
    <!-- Sidebar -->
    <aside class="sidebar bg-white border-end p-3" style="width: 220px;">
      <div class="mb-4 text-center">
        <span class="fs-4 fw-bold">Welcome, {{ userFullName || 'User' }}</span>
      </div>
      <ul class="nav flex-column gap-2">
        <li class="nav-item">
          <a class="nav-link" :class="{active: isActive('/dashboard')}" @click="go('/dashboard')">Home</a>
        </li>
        <li class="nav-item">
          <a class="nav-link" :class="{active: isActive('/profile')}" @click="go('/profile')">Profile</a>
        </li>
        <li class="nav-item">
          <a class="nav-link" :class="{active: isActive('/scores')}" @click="go('/scores')">Scores</a>
        </li>
        <li class="nav-item">
          <a class="nav-link" :class="{active: isActive('/summary')}" @click="go('/user_summary')">Summary</a>
        </li>
        <li class="nav-item mt-3">
          <a class="nav-link text-danger" @click="logout">Logout</a>
        </li>
      </ul>
    </aside>

    <!-- Main Content -->
    <main class="flex-grow-1 d-flex justify-content-center align-items-center" style="background: #f3f7fa;">
      <div class="card glass shadow p-4" style="max-width: 500px; width: 100%;">
        <h2 class="mb-4 text-center">My Profile</h2>
        <div v-if="profileLoaded">
          <div class="mb-3"><strong>Your Name :</strong> {{ user.full_name }}</div>
          <div class="mb-3"><strong>Email :</strong> {{ user.email }}</div>
          <div class="mb-3"><strong>Stream :</strong> {{ user.stream }}</div>
          <div class="mb-3"><strong>DOB :</strong> {{ user.DOB }}</div>
          <div class="mb-3"><strong>Password :</strong> xxxxxxxx
            <router-link to="/forgot-password" class="ms-2 link-primary" style="font-size: 0.98em;">Forgot Password?</router-link>
          </div>
          <div class="mb-3"><strong>Your ID :</strong> {{ user.id }}</div>
        </div>
        <div v-else class="text-center">Loading...</div>
        <div class="d-flex justify-content-center mt-4">
          <button class="btn btn-outline-primary px-4" @click="goBack">Back to Home</button>
        </div>
        <div class="text-center mt-4">
          <span class="note-text">
            <b>NOTE :</b>
            <span style="color: #e74c3c; font-weight: bold;">
              If you want to UPDATE your Details ---&gt; Contact the Administrator
            </span>
          </span>
        </div>
      </div>
    </main>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()
const user = ref({
  full_name: '',
  email: '',
  stream: '',
  DOB: '',
  id: ''
})
const profileLoaded = ref(false)
const userFullName = ref('')

onMounted(async () => {
  const token = localStorage.getItem('authToken')
  if (!token) {
    router.push('/login')
    return
  }
  try {
    // Fetch user profile to get full name
    const profileRes = await fetch('http://localhost:5000/api/user_profile', {
      headers: {
        'Content-Type': 'application/json',
        'Authentication-Token': token
      }
    })
    if (profileRes.ok) {
      const profileData = await profileRes.json()
      userFullName.value = profileData.full_name || ''
    }

    const response = await fetch('http://localhost:5000/api/user_profile', {
      headers: {
        'Content-Type': 'application/json',
        'Authentication-Token': token
      }
    })
    if (response.ok) {
      const data = await response.json()
      user.value = {
        full_name: data.full_name,
        email: data.email,
        stream: data.stream,
        DOB: data.DOB,   // Use data.DOB (uppercase) as returned by backend
        id: data.id      // Use data.id as returned by backend
    }

      profileLoaded.value = true
    } else {
      profileLoaded.value = true
    }
  } catch {
    profileLoaded.value = true
  }
})

function go(path) {
  router.push(path)
}
function isActive(path) {
  return router.currentRoute.value.path === path
}
function logout() {
  localStorage.clear()
  router.push('/login')
}
function goBack() {
  router.push('/dashboard')
}
</script>

<style scoped>
.user-dashboard {
  min-height: 100vh;
}
.sidebar {
  min-height: 100vh;
  border-radius: 0 18px 18px 0;
  box-shadow: 2px 0 16px 0 rgba(31, 38, 135, 0.05);
}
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
.note-text {
  font-size: 1.07em;
  font-weight: bold;
  color: #2d3436;
  background: rgba(255,255,255,0.7);
  padding: 0.6em 1.2em;
  border-radius: 10px;
  display: inline-block;
}
</style>
