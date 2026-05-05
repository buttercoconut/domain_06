<template>
  <div class="dashboard">
    <h2>공정 관리 대시보드</h2>
    <p>현재 공정 진행률: {{ progress }}%</p>
    <button @click="refresh">새로고침</button>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import axios from 'axios';

const progress = ref(0);
const refresh = async () => {
  const res = await axios.get('/api/progress');
  progress.value = res.data.progress;
};

onMounted(refresh);
</script>

<style scoped>
.dashboard { padding: 1rem; }
</style>
