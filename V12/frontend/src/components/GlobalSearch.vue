<template>
  <div class="global-search-bar glass d-flex align-items-center p-2">
    <input
      v-model="searchTerm"
      @keyup.enter="performSearch"
      class="form-control search-input"
      type="text"
      placeholder="Enter The Keyword"
    />
    <button class="btn btn-primary ms-2" @click="performSearch">Search</button>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useRouter, useRoute } from 'vue-router'

const router = useRouter()
const route = useRoute()
const searchTerm = ref('')

const isAdmin = computed(() => route.path.startsWith('/admin'))

async function performSearch() {
  if (!searchTerm.value.trim()) return
  // Use 'search' as the query parameter to match backend
  router.push({
    path: isAdmin.value ? '/admin/search_results' : '/search_results',
    query: { search: searchTerm.value }
  })
}
</script>


<style scoped>
.global-search-bar {
  background: rgba(255,255,255,0.25);
  border-radius: 18px;
  box-shadow: 0 2px 16px 0 rgba(31, 38, 135, 0.08);
  position: absolute;
  top: 24px;
  right: 32px;
  min-width: 340px;
  max-width: 440px;
  z-index: 10;
}
.search-input {
  background: transparent;
  border: none;
  font-size: 1.1rem;
  color: #222;
  outline: none;
  box-shadow: none;
}
.search-input::placeholder {
  color: #888;
  opacity: 1;
}
</style>
