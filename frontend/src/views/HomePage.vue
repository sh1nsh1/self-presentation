<script setup lang="ts">
import { useRouter } from 'vue-router'

const router = useRouter()

function goToForm() {
  router.push('/send_message')
}
</script>

<template>
  <div class="home">
    <h1>Welcome</h1>
    <p>This is a self-presentation site.</p>

    <h2>About</h2>
    <p>Here you can learn more about me and my projects.</p>

    <h3>Skills</h3>
    <p>Python, FastAPI, Vue.js, PostgreSQL, Docker, and more.</p>

    <h4>Contact</h4>
    <p>Feel free to leave me a message using the form.</p>

    <button @click="goToForm">Go to form</button>
  </div>
</template>

<style scoped>
.home {
  max-width: 600px;
  margin: 60px auto;
  font-family: system-ui, sans-serif;
}
button {
  margin-top: 24px;
  padding: 10px 24px;
  font-size: 16px;
  cursor: pointer;
}
</style>
