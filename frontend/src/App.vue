<template>
    <Navbar></Navbar>
    <main class="main-content">
        <router-view></router-view>
    </main>
    <Footer></Footer>
</template>

<script setup>
import { onMounted } from "vue";
import Navbar from './components/navbar.vue'
import Footer from './components/footer.vue'
</script>

<style>
html,
body {
    margin: 0;
    padding: 0;
    height: 100%;
}


#app {
    display: flex;
    flex-direction: column;
    min-height: 100vh;
}

.main-content {
    flex: 1 0 auto;
}

footer {
    flex-shrink: 0;
}
</style>