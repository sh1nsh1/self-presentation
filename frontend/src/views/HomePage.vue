<script setup lang="ts">
import { useRouter } from 'vue-router'

const router = useRouter()

function goToForm() {
  router.push('/send_message')
}
</script>

<template>
  <div class="home">
    <h1>About me</h1>
    <p>This is a self-presentation site.</p>
    <br />

    <h2>Tech-stach</h2>
    <p>C# - ASP.NET</p>
    <p>Python - FastAPI</p>
    <p>JS/TS - Vue3, React</p>
    <p>DB - PostgreSQL, MySQL, SQLite</p>
    <p>Git, Docker, Redis, RabbitMQ</p>
    <br />

    <h2>Experience</h2>
    <p>
      Обладаю опытом работы в качестве frontend-разработчика в своём университете и
      full-stack-разработчика в федеральной IT-компании
    </p>
    <br />

    <h2>Specialization</h2>
    <p>Full-stack с уклоном в backend разработку</p>
    <br />

    <h1>Work attitude</h1>
    <h2>Tasks</h2>
    <p>В работе исполнителен, точен, эффективен</p>
    <p>
      Руководствуюсь тем, что "лучше уточнить и показаться глупым, но выполнить задачу, чем не
      уточнять, не выполнить задачу и показаться глупым
    </p>
    <br />
    <h2>AI</h2>
    <p>
      Использую AI и как замену поисковой строки, и как агента в разработке, которому можно
      делегировать простые задачи и с которым можно советововаться по различным вопросам
    </p>
    <br />

    <h1>Cases</h1>
    <p>
      В университете я занимался сайтами различной сложности - информацонные сайты без сложной
      логики, сайты с комплексной логикой, взаимодействуюей с бэкендом и базами данных
    </p>
    <p>
      В федеральной IT компании я занимался сопровождением высоконагруженной системой - Единой
      расчётной системы, где в мои задачи входил анализ ошибок и поиск решений по их исправлению.
      Мне приходилось править как внутреннюю логику системы, так и внешний интерфейс. Также хотелось
      бы выделить следующие кейсы - заметная оптимизация времени исполнения запроса, путем
      масштабного рефакторинга SQL-скрипта, а также работа над улучшением алгоритма деперсонализации
      базы данных.
    </p>
    <br />

    <h1>Contacts</h1>
    <a href="https://github.com/sh1nsh1">GitHub</a>
    <a href="https://t.me/clymm">Telegram</a>
    <a href="mailto:clymmlumiere@gmail.com">Email</a>
    <a href="https://kazan.hh.ru/resume/05a2d319ff0fced09a0039ed1f663075506647?print=true"
      >Резюме</a
    >
    <br />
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
