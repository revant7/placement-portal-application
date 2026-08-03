<template>
    <div class="container d-flex justify-content-center align-items-center vh-100">
        <div class="card shadow p-4" style="width: 350px;">
            <h3 class="text-center mb-3">Login</h3>
            <form>
                <div class="mb-3">
                    <label class="form-label">Email</label>
                    <input type="email" class="form-control" placeholder="Enter Email" v-model="form.email">
                </div>
                <div class="mb-3">
                    <label class="form-label">Password</label>
                    <input type="password" class="form-control" placeholder="Enter Password" v-model="form.password">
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
const api = 'http://127.0.0.1:5000'
let form = reactive({
    email:'',
    password:'',
})
async function loginUser(){
    console.log(form)
    let response = await fetch(api+'/login', {
        method:'POST',
        headers:{
            "content-type":"application/json",
            "x-api-key":"iitm-placement-portal-project"
        },
        body: JSON.stringify(form)
    })
    console.log(await response.json())
}
</script>