<template>
<Navbar></Navbar>
<main>
    <router-view></router-view>
</main>
<Footer></Footer>
</template>

<script setup>
import { onMounted } from "vue";
import Navbar from './components/navbar.vue'
import Footer from './components/footer.vue'
</script>