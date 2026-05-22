<script setup lang="ts">
import { reactive, ref } from 'vue'
import { useRouter } from 'vue-router'
import axios from 'axios'

// ---------- Types ----------

interface FormData {
  name: string
  phone: string
  email: string
  comment: string
}

interface FormErrors {
  name?: string
  phone?: string
  email?: string
  comment?: string
}

// ---------- State ----------

const router = useRouter()

const form = reactive<FormData>({
  name: '',
  phone: '',
  email: '',
  comment: '',
})

const errors = reactive<FormErrors>({})
const success = ref<string>('')
const submitting = ref<boolean>(false)

const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/

// ---------- Validation ----------

function validate(): boolean {
  errors.name = undefined
  errors.phone = undefined
  errors.email = undefined
  errors.comment = undefined

  if (!form.name.trim()) errors.name = 'Name is required'
  if (!form.phone.trim()) errors.phone = 'Phone is required'

  if (!form.email.trim()) {
    errors.email = 'Email is required'
  } else if (!emailRegex.test(form.email)) {
    errors.email = 'Invalid email format'
  }

  if (!form.comment.trim()) errors.comment = 'Comment is required'

  return !errors.name && !errors.phone && !errors.email && !errors.comment
}

// ---------- Submit ----------

async function submit(): Promise<void> {
  if (!validate()) return

  submitting.value = true
  success.value = ''

  try {
    const res = await axios.post<{ message: string; data: FormData }>(
      'http://135.106.139.234:8000/send_message',
      form,
    )
    success.value = 'Message sent successfully!'

    // Очищаем форму
    form.name = ''
    form.phone = ''
    form.email = ''
    form.comment = ''
  } catch (err: any) {
    const detail = err?.response?.data?.detail ?? err.message
    alert('Failed to send: ' + detail)
  } finally {
    submitting.value = false
  }
}
</script>

<template>
  <div class="form-page">
    <h1>Send a message</h1>

    <form @submit.prevent="submit">
      <label>
        Name
        <input v-model="form.name" />
        <span class="error" v-if="errors.name">{{ errors.name }}</span>
      </label>

      <label>
        Phone
        <input v-model="form.phone" type="tel" />
        <span class="error" v-if="errors.phone">{{ errors.phone }}</span>
      </label>

      <label>
        Email
        <input v-model="form.email" type="email" />
        <span class="error" v-if="errors.email">{{ errors.email }}</span>
      </label>

      <label>
        Comment
        <textarea v-model="form.comment" rows="4"></textarea>
        <span class="error" v-if="errors.comment">{{ errors.comment }}</span>
      </label>

      <button type="submit" :disabled="submitting">
        {{ submitting ? 'Sending...' : 'Send' }}
      </button>

      <p class="success" v-if="success">{{ success }}</p>
    </form>

    <button @click="router.push('/home')" class="back">← Back</button>
  </div>
</template>

<style scoped>
.form-page {
  max-width: 480px;
  margin: 60px auto;
  font-family: system-ui, sans-serif;
}
label {
  display: block;
  margin-bottom: 16px;
}
input,
textarea {
  display: block;
  width: 100%;
  padding: 8px;
  margin-top: 4px;
  font-size: 14px;
  box-sizing: border-box;
}
.error {
  color: red;
  font-size: 12px;
}
.success {
  color: green;
  font-weight: bold;
}
button {
  padding: 10px 24px;
  font-size: 16px;
  cursor: pointer;
}
button:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}
.back {
  margin-top: 16px;
  background: none;
  border: none;
  color: #555;
  text-decoration: underline;
  cursor: pointer;
}
</style>
