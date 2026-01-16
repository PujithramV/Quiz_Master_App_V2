<template>
  <div class="glass p-4">
    <div class="d-flex justify-content-between align-items-center mb-4">
      <h2 class="fw-bold mb-0">Search Results for "{{ searchTerm }}"</h2>
      <button class="btn btn-outline-secondary" @click="goToDashboard">
        Back to Dashboard
      </button>
    </div>
    <div v-if="loading" class="text-center py-5">
      <span class="spinner-border text-primary" role="status"></span>
    </div>
    <div v-else>
      <template v-if="hasResults">
        <div v-if="subjects.length" class="mb-4">
          <h5 class="fw-semibold mb-3">Subjects</h5>
          <div class="row g-3">
            <div
              v-for="s in subjects"
              :key="s.sub_id"
              class="col-12 col-md-6 col-lg-4"
            >
              <div class="result-card subject-card shadow-sm h-100">
                <div class="card-body d-flex flex-column align-items-start">
                  <div class="d-flex align-items-center mb-2">
                    <span class="badge me-2">#{{ s.sub_id }}</span>
                    <span class="fs-5 fw-bold">{{ s.sub_name }}</span>
                  </div>
                  <div class="text-muted small mb-1">About:</div>
                  <div class="mb-2">{{ s.sub_about }}</div>
                </div>
              </div>
            </div>
          </div>
        </div>
        <div v-if="chapters.length" class="mb-4">
          <h5 class="fw-semibold mb-3">Chapters</h5>
          <div class="row g-3">
            <div
              v-for="c in chapters"
              :key="c.chap_id"
              class="col-12 col-md-6 col-lg-4"
            >
              <div class="result-card chapter-card shadow-sm h-100">
                <div class="card-body d-flex flex-column align-items-start">
                  <div class="d-flex align-items-center mb-2">
                    <span class="badge me-2">#{{ c.chap_id }}</span>
                    <span class="fs-5 fw-bold">{{ c.chap_name }}</span>
                  </div>
                  <div class="text-muted small mb-1">About:</div>
                  <div class="mb-2">{{ c.chap_about }}</div>
                </div>
              </div>
            </div>
          </div>
        </div>
        <div v-if="quizzes.length" class="mb-4">
          <h5 class="fw-semibold mb-3">Quizzes</h5>
          <div class="row g-3">
            <div
              v-for="q in quizzes"
              :key="q.qz_id"
              class="col-12 col-md-6 col-lg-4"
            >
              <div class="result-card quiz-card shadow-sm h-100">
                <div class="card-body d-flex flex-column align-items-start">
                  <div class="d-flex align-items-center mb-2">
                    <span class="badge me-2">#{{ q.qz_id }}</span>
                    <span class="fs-5 fw-bold">{{ q.qz_name }}</span>
                  </div>
                  <div class="small text-muted mb-1">
                    <span class="me-2"><i class="bi bi-bookmark"></i> {{ q.subject }}</span>
                    <span><i class="bi bi-journal"></i> {{ q.chapter }}</span>
                  </div>
                  <div class="small text-secondary mb-1">
                    <i class="bi bi-calendar-event"></i> {{ q.date }}
                  </div>
                  <div class="small text-secondary">
                    <i class="bi bi-clock"></i> Duration: {{ q.time_dur }} min
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
        <div v-if="questions.length" class="mb-4">
          <h5 class="fw-semibold mb-3">Questions</h5>
          <div class="row g-3">
            <div
              v-for="ques in questions"
              :key="ques.ques_id"
              class="col-12 col-md-6 col-lg-4"
            >
              <div class="result-card question-card shadow-sm h-100">
                <div class="card-body d-flex flex-column align-items-start">
                  <div class="d-flex align-items-center mb-2">
                    <span class="badge me-2">#{{ ques.ques_id }}</span>
                    <span class="fw-bold">Q:</span>
                  </div>
                  <div class="mb-2">{{ ques.ques_stat }}</div>
                  <div class="text-muted small">Quiz ID: {{ ques.quiz_id }}</div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </template>
      <div v-if="!hasResults" class="text-muted text-center py-5 fs-5">No results found.</div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, computed, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'

const route = useRoute()
const router = useRouter()
const searchTerm = ref(route.query.search || '')
const loading = ref(true)
const subjects = ref([])
const chapters = ref([])
const quizzes = ref([])
const questions = ref([])

const hasResults = computed(() =>
  subjects.value.length || chapters.value.length || quizzes.value.length || questions.value.length
)

function goToDashboard() {
  router.push('/admin')
}

async function fetchResults() {
  if (!searchTerm.value) {
    loading.value = false;
    subjects.value = [];
    chapters.value = [];
    quizzes.value = [];
    questions.value = [];
    return;
  }
  loading.value = true;
  const token = localStorage.getItem('authToken');
  try {
    const response = await fetch(
      `http://localhost:5000/api/search_admin?search=${encodeURIComponent(searchTerm.value)}`,
      {
        headers: {
          'Content-Type': 'application/json',
          'Authentication-Token': token
        }
      }
    );
    if (response.ok) {
      const data = await response.json();
      subjects.value = data.subjects || [];
      chapters.value = data.chapters || [];
      quizzes.value = data.quizzes || [];
      questions.value = data.questions || [];
    } else {
      // Try to extract error message
      let errorMsg = "Unknown error";
      try {
        const err = await response.json();
        errorMsg = err.message || errorMsg;
      } catch {
        errorMsg = await response.text();
      }
      subjects.value = [];
      chapters.value = [];
      quizzes.value = [];
      questions.value = [];
      alert("Search failed: " + errorMsg);
    }
  } catch (e) {
    subjects.value = [];
    chapters.value = [];
    quizzes.value = [];
    questions.value = [];
    alert("Network error: " + e.message);
  }
  loading.value = false;
}

onMounted(fetchResults)

watch(
  () => route.query.search,
  (newVal) => {
    searchTerm.value = newVal || ''
    fetchResults()
  }
)
</script>

<style scoped>
.glass {
  background: rgba(255, 255, 255, 0.25) !important;
  backdrop-filter: blur(16px) saturate(180%);
  -webkit-backdrop-filter: blur(16px) saturate(180%);
  border: 1.5px solid rgba(255, 255, 255, 0.3);
  border-radius: 18px;
  margin-top: 32px;
  margin-bottom: 32px;
  box-shadow: 0 4px 32px rgba(31, 38, 135, 0.10);
}

.result-card {
  background: rgba(255,255,255,0.55);
  border-radius: 16px;
  border: 1px solid rgba(200, 200, 255, 0.18);
  transition: box-shadow 0.2s;
  min-height: 160px;
  display: flex;
  flex-direction: column;
  justify-content: center;
}
.result-card:hover {
  box-shadow: 0 8px 32px rgba(31, 38, 135, 0.15);
  background: rgba(255,255,255,0.75);
}

.subject-card .badge {
  background: linear-gradient(90deg, #6a82fb 0%, #fc5c7d 100%);
  color: #fff;
}
.chapter-card .badge {
  background: linear-gradient(90deg, #11998e 0%, #38ef7d 100%);
  color: #fff;
}
.quiz-card .badge {
  background: linear-gradient(90deg, #f7971e 0%, #ffd200 100%);
  color: #222 !important;
}
.question-card .badge {
  background: linear-gradient(90deg, #43cea2 0%, #185a9d 100%);
  color: #fff !important;
}

h2 {
  margin-bottom: 24px;
}
h5 {
  margin-bottom: 16px;
}
.text-muted {
  color: #888;
}
</style>
