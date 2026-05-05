<template>
  <div class="safety-inspection">
    <h2>안전 점검 입력</h2>
    <form @submit.prevent="submit">
      <label for="date">날짜</label>
      <input id="date" v-model="date" type="date" required />
      <label for="inspector">검사자</label>
      <input id="inspector" v-model="inspector" required />
      <label for="issues">문제점</label>
      <textarea id="issues" v-model="issues" required />
      <button type="submit">저장</button>
    </form>
  </div>
</template>

<script setup>
import { ref } from 'vue';
import axios from 'axios';

const date = ref('');
const inspector = ref('');
const issues = ref('');

const submit = async () => {
  await axios.post('/api/safety', {
    date: date.value,
    inspector: inspector.value,
    issues: issues.value,
  });
  alert('저장 완료');
};
</script>
