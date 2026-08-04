<template>
<Navbar></Navbar>
<main>
    <router-view></router-view>
</main>
<Footer></Footer>
</template>

<script setup>
import { onMounted } from "vue";
import { isLoggedIn, role } from "./auth";
const api = "http://localhost:5000";

async function checkLogin(){
    const response=await fetch(api+"/check-login",{
        credentials:"include"
    })
    if(response.ok){
        isLoggedIn.value=true;
        role.value=(await response.json()).role;
    }
    else{
        isLoggedIn.value=false;
        role.value = null;
    }
}
onMounted(()=>{
    checkLogin();
})

</script>