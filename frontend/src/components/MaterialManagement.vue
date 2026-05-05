<template>
  <div class="material-management">
    <h2>자재 관리</h2>
    <ul>
      <li v-for="item in materials" :key="item.id">
        {{ item.name }} - 재고: {{ item.stock }}개
      </li>
    </ul>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import axios from 'axios';

const materials = ref([]);
const loadMaterials = async () => {
  const res = await axios.get('/api/materials');
  materials.value = res.data.materials;
};

onMounted(loadMaterials);
</script>
