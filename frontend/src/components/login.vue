<template>
    <div class="container d-flex justify-content-center py-5">
        <div class="card shadow p-4" style="width: 350px;">
            <h3 class="text-center mb-3">Login</h3>
            <form>
                <div class="mb-3">
                    <label class="form-label">Email</label>
                    <input type="email" class="form-control" placeholder="name@example.com" v-model="form.email">
                </div>
                <div class="mb-3">
                    <label class="form-label">Password</label>
                    <input type="password" class="form-control" placeholder="Enter password" v-model="form.password">
                </div>
                <button class="btn btn-primary w-100" type="button" v-on:click="loginUser">Login</button>
            </form>
            <div class="text-center mt-3">
                <small>Don't have an account? <a href="register.html">Register</a></small>
            </div>
        </div>
    </div>
</template>

<script setup>
import { reactive } from 'vue';
import { isLoggedIn, role, api } from "../auth";
import { useRouter } from 'vue-router';

const router = useRouter()

let form = reactive({
    email:'',
    password:'',
})
async function loginUser(){
    let response = await fetch(api+'/login', {
        method:'POST',
        credentials: 'include',
        headers:{
            "content-type":"application/json",
            "x-api-key":"iitm-placement-portal-project"
        },
        body: JSON.stringify(form)
    })
    if (await response.ok){
        let data = await response.json()
        console.log(data)
        isLoggedIn.value = true;
        role.value = data.user.role
        router.push(`/${role.value}/dashboard`)
    } else if (await response.status == 401){
        let data = await response.json()
        alert(data.message)
    } else if (await response.status == 400){
        let data = await response.json()
        alert(data.message)
    } else {
        let data = await response.json()
        alert(data.message)

    }
}
</script>