import { createRouter, createWebHistory } from 'vue-router'
import HomePage from '../views/HomePage.vue'
import SendMessagePage from '../views/SendMessagePage.vue'

const routes = [
  { path: '/', redirect: '/home' },
  { path: '/home', component: HomePage },
  { path: '/send_message', component: SendMessagePage },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

export default router
