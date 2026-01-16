<template>
  <div class="d-flex justify-content-center align-items-center" style="min-height: 100vh; background: #f3f7fa;">
    <div class="card glass shadow p-4" style="max-width: 500px; width: 100%;">
      <h2 class="mb-4 text-center">Question Details</h2>
      <div v-if="loaded">
        <div class="mb-3">
          <strong>Question ID:</strong> {{ question.ques_id }}
        </div>
        <div class="mb-3">
          <strong>Question Statement:</strong>
          <div>{{ question.ques_stat }}</div>
        </div>
        <div class="mb-3">
          <strong>Option (a):</strong> {{ question.opt_1 }}
        </div>
        <div class="mb-3">
          <strong>Option (b):</strong> {{ question.opt_2 }}
        </div>
        <div class="mb-3">
          <strong>Option (c):</strong> {{ question.opt_3 }}
        </div>
        <div class="mb-3">
          <strong>Option (d):</strong> {{ question.opt_4 }}
        </div>
        <div class="mb-3">
          <strong>Correct Option:</strong>
          <span class="badge bg-success correct-option-badge">
            {{ correctOptionText }}
          </span>
        </div>
      </div>
      <div v-else class="text-center">Loading...</div>
      <div class="d-flex justify-content-center mt-4">
        <button class="btn btn-outline-secondary px-4" @click="goBack">Back</button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRouter, useRoute } from 'vue-router'

const router = useRouter()
const route = useRoute()
const question = ref({})
const loaded = ref(false)

onMounted(async () => {
  const token = localStorage.getItem('authToken')
  if (!token) {
    router.push('/login')
    return
  }
  try {
    const response = await fetch(`http://localhost:5000/api/questions/${route.params.qId}`, {
      headers: {
        'Content-Type': 'application/json',
        'Authentication-Token': token
      }
    })
    if (response.ok) {
      question.value = await response.json()
      loaded.value = true
    } else {
      question.value = {}
      loaded.value = true
    }
  } catch {
    question.value = {}
    loaded.value = true
  }
})

const correctOptionText = computed(() => {
  if (!question.value.opt_c) return 'Not specified'
  switch ((question.value.opt_c || '').toLowerCase()) {
    case 'a': return `Option (a): ${question.value.opt_1}`
    case 'b': return `Option (b): ${question.value.opt_2}`
    case 'c': return `Option (c): ${question.value.opt_3}`
    case 'd': return `Option (d): ${question.value.opt_4}`
    default: return question.value.opt_c
  }
})

function goBack() {
  // Optionally, route back to the questions dashboard for this quiz
  router.back()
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

.correct-option-badge {
  font-size: 0.8rem;
  padding: 0.5em 0.5em;
  letter-spacing: 0.5px;
}

</style>
