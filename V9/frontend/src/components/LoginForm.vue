<template>
  <div class="d-flex justify-content-center align-items-center"
    style="min-height: 100vh; background: #f3f7fa; margin: 0; padding: 0;">
    <div class="card glass shadow p-4" style="max-width: 400px; width: 100%;">
      <h2 class="mb-4 text-center">User Login</h2>
      <form @submit.prevent="handleLogin">
        <div class="mb-3">
          <label for="email" class="form-label">Email address</label>
          <input
            id="email"
            type="email"
            class="form-control"
            v-model="email"
            required
            autocomplete="email"
            placeholder="Enter your email"
          />
          <div class="form-text">We'll never share your email with anyone else.</div>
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
            autocomplete="current-password"
            placeholder="Enter your password"
          />
          <div class="form-text">
            Your password must be 8-20 characters long, contain letters and numbers, and must not contain spaces, special characters, or emoji.
          </div>
        </div>
        <div class="d-flex justify-content-end mb-3">
          <router-link to="/forgot-password" class="link-primary">Forgot Password?</router-link>
        </div>
        <div class="d-flex gap-3 justify-content-center">
          <button type="submit" class="btn btn-primary px-4">Login</button>
          <button type="button" class="btn btn-outline-primary px-4" @click="goToRegister">Register</button>
        </div>
      </form>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'

const email = ref('')
const password = ref('')
const router = useRouter()

async function handleLogin() {
  try {
    const response = await fetch('http://localhost:5000/api/login', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        email: email.value,
        password: password.value
      })
    });

    const data = await response.json();

    if (!response.ok) {
      if (data.message && data.message.toLowerCase().includes('user not found')) {
        alert('User not found. Redirecting to Register page.');
        router.push('/register');
        return;
      }
      if (data.message && data.message.toLowerCase().includes('invalid password')) {
        alert('Invalid password');
        return;
      }
      alert(data.message || 'Login failed');
      return;
    }

    // Ensure the backend returns the correct structure
    if (data.user && data.user.auth_token) {
      localStorage.setItem('authToken', data.user.auth_token);
      localStorage.setItem('userEmail', data.user.email);
      localStorage.setItem('userRoles', JSON.stringify(data.user.roles));
    } else if (data.auth_token) {
      // Fallback if backend returns token at root level
      localStorage.setItem('authToken', data.auth_token);
      localStorage.setItem('userEmail', data.email || email.value);
      localStorage.setItem('userRoles', JSON.stringify(data.roles || []));
    } else {
      alert('Login failed: No authentication token received.');
      return;
    }

    alert('Login successful!');
    // Detect roles for redirect
    const roles = Array.isArray(data.user?.roles) ? data.user.roles
      : Array.isArray(data.roles) ? data.roles
      : [];
    if (roles.includes('admin')) {
      router.push('/admin');
    } else {
      router.push('/dashboard');
    }
  } catch (error) {
    alert('Network error. Please try again.');
  }
}

function goToRegister() {
  router.push('/register')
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

a.link-primary:hover {
  text-decoration: underline;
}
</style>
