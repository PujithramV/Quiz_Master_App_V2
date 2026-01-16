<template>
  <div class="quiz-attempt d-flex justify-content-center align-items-center" style="min-height:100vh; background:#f3f7fa;">
    <div class="card glass shadow p-4 quiz-card" style="width:100%;">
      <div class="quiz-title-row position-relative mb-2">
        <h2 class="quiz-title text-center mb-0">Quiz: {{ quizTitle }}</h2>
        <div v-if="timer > 0" class="timer-box">
          <i class="bi bi-clock-history me-1"></i>
          <span :class="{'text-danger': timer <= 60}">
            {{ formattedTimer }}
          </span>
        </div>
      </div>
      <div v-if="loaded && questions.length">
        <div class="mb-3">
          
          <span class="question-statement"> <strong>Q{{ currentIndex + 1 }}:</strong> {{ currentQuestion.ques_stat }}</span>
        </div>
        <div class="mb-3" v-for="(opt, idx) in options" :key="idx">
          <input
            type="radio"
            :id="'opt'+idx"
            :value="opt.value"
            v-model="userAnswers[currentQuestion.ques_id]"
            :name="'question-' + currentQuestion.ques_id"
          />
          <label :for="'opt'+idx" class="option-label">{{ opt.label }}</label>
        </div>
        <div class="d-flex justify-content-between mt-4">
          <button class="btn btn-outline-secondary" :disabled="currentIndex === 0" @click="prevQuestion">Prev. Question</button>
          <button
            class="btn btn-primary"
            @click="saveAndNext"
            :disabled="!userAnswers[currentQuestion.ques_id] && !isLastQuestion"
            v-if="!isLastQuestion"
          >Save & Next</button>
          <button class="btn btn-success" v-if="isLastQuestion" @click="submitQuiz">Submit</button>
        </div>
        <div v-if="message" class="alert alert-info text-center mt-3">{{ message }}</div>
      </div>
      <div v-else-if="loaded" class="text-center text-danger">
        No questions found or invalid quiz data.
      </div>
      <div v-else class="text-center">Loading...</div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'

const route = useRoute()
const router = useRouter()
const quizId = route.params.quizId
const quizTitle = ref('Quiz')
const questions = ref([])
const userAnswers = ref({})
const currentIndex = ref(0)
const message = ref('')
const loaded = ref(false)
const timer = ref(0) // in seconds
let timerInterval = null

const formattedTimer = computed(() => {
  const mins = Math.floor(timer.value / 60)
  const secs = timer.value % 60
  return `${mins.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`
})

onMounted(async () => {
  if (!quizId) {
    message.value = 'Invalid Quiz. Please try again from the dashboard.'
    loaded.value = true
    return
  }
  const token = localStorage.getItem('authToken')
  try {
    const res = await fetch(`http://localhost:5000/api/questions?quiz_id=${quizId}`, {
      headers: { 'Content-Type': 'application/json', 'Authentication-Token': token }
    })
    if (!res.ok) {
      message.value = 'Quiz not found or you are not authorized.'
      loaded.value = true
      return
    }
    questions.value = await res.json()

    const quizRes = await fetch(`http://localhost:5000/api/quizzes/${quizId}`, {
      headers: { 'Content-Type': 'application/json', 'Authentication-Token': token }
    })
    if (quizRes.ok) {
      const quizData = await quizRes.json()
      quizTitle.value = quizData.qz_name || 'Quiz'
      timer.value = Number(quizData.time_dur) * 60
      startTimer()
    }
    loaded.value = true
  } catch {
    message.value = 'Failed to load quiz.'
    loaded.value = true
  }
})

function startTimer() {
  if (timerInterval) clearInterval(timerInterval)
  timerInterval = setInterval(() => {
    if (timer.value > 0) {
      timer.value--
    }
    if (timer.value === 0) {
      clearInterval(timerInterval)
      autoSubmitQuiz()
    }
  }, 1000)
}

onUnmounted(() => {
  if (timerInterval) clearInterval(timerInterval)
})

function autoSubmitQuiz() {
  message.value = "Time's up! Submitting your quiz..."
  submitQuiz()
}

const currentQuestion = computed(() => questions.value[currentIndex.value] || {})
const isLastQuestion = computed(() => currentIndex.value === questions.value.length - 1)
const options = computed(() => [
  { label: currentQuestion.value.opt_1, value: 'a' },
  { label: currentQuestion.value.opt_2, value: 'b' },
  { label: currentQuestion.value.opt_3, value: 'c' },
  { label: currentQuestion.value.opt_4, value: 'd' }
].filter(opt => opt.label))

function saveAndNext() {
  if (!isLastQuestion.value) currentIndex.value++
}
function prevQuestion() {
  if (currentIndex.value > 0) currentIndex.value--
}
async function submitQuiz() {
  if (timerInterval) clearInterval(timerInterval)
  const token = localStorage.getItem('authToken')
  const answers = Object.entries(userAnswers.value).map(([ques_id, selected]) => ({
    ques_id: Number(ques_id),
    selected
  }))
  try {
    const res = await fetch(`http://localhost:5000/api/quizzes/${quizId}/submit`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', 'Authentication-Token': token },
      body: JSON.stringify({
        answers,
        time_atmpt: new Date().toISOString().slice(0, 16).replace('T', ' ')
      })
    })
    const data = await res.json()
    if (res.ok) {
      message.value = 'Quiz submitted successfully!'
      setTimeout(() => {
        localStorage.removeItem('currentQuizId')
        router.push('/dashboard')
      }, 1200)
    } else {
      message.value = data.message || 'Failed to submit quiz.'
    }
  } catch {
    message.value = 'Network error.'
  }
}
</script>

<style scoped>
.glass {
  background: rgba(255,255,255,0.25) !important;
  backdrop-filter: blur(16px) saturate(180%);
  border: 1.5px solid rgba(255,255,255,0.3);
  border-radius: 24px;
}
.card {
  border-radius: 24px;
}
.quiz-card {
  max-width: 800px;
  min-width: 340px;
  padding: 2.5rem 2.5rem 2rem 2.5rem;
}
.quiz-title-row {
  display: flex;
  justify-content: center;
  align-items: center;
  position: relative;
  min-height: 48px;
}
.quiz-title {
  flex: 1 1 auto;
  text-align: center;
  font-size: 2.1rem;
  font-weight: 700;
  margin: 0;
}
.timer-box {
  position: absolute;
  right: 0.5rem;
  top: 50%;
  transform: translateY(-50%);
  font-weight: bold;
  font-size: 1.2em;
  background: rgba(255,255,255,0.7);
  border-radius: 8px;
  padding: 0.3em 0.8em;
  min-width: 82px;
  text-align: center;
}

.question-statement {
  font-size: 1.35rem;
  font-weight: 600;
  line-height: 1.5;
  color: #222;
  margin-left: 0.3em;
  display: inline;
}
.option-label {
  font-size: 1.25rem;
  font-weight: 600;
  margin-left: 0.4em;
  cursor: pointer;
  color: #222;
  line-height: 1.5;
  display: inline;
}

.text-danger {
  color: #e74c3c !important;
}
</style>
