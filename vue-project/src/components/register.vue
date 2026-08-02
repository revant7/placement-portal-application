<template>
    <div class="container d-flex justify-content-center align-items-center vh-100">
        <div class="card shadow p-4" style="width: 400px;">
            <h3 class="text-center mb-3">Register</h3>
            <form>
                <div class="mb-3">
                    <label class="form-label">First Name</label>
                    <input type="text" class="form-control" placeholder="John" v-model="form.firstName">
                </div>
                <div class="mb-3">
                    <label class="form-label">Last Name</label>
                    <input type="text" class="form-control" placeholder="Doe" v-model="form.lastName">
                </div>
                <div class="mb-3">
                    <label class="form-label">Email</label>
                    <input type="email" class="form-control" placeholder="example@gmail.com" v-model="form.email">
                </div>
                <div class="mb-3">
                    <label class="form-label">Phone Number</label>
                    <input type="text" class="form-control" placeholder="9999XXXXXX" v-model="form.phoneNo">
                </div>
                <div class="mb-3">
                    <label class="form-label">Password</label>
                    <input type="password" class="form-control" placeholder="Create a password" v-model="form.password">
                </div>
                <div class="mb-3">
                    <select class="form-select" v-model="form.role">
                        <option selected>Select Role</option>
                        <option value="company">Company</option>
                        <option value="student">Student</option>
                    </select>
                </div>
                <button class="btn btn-success w-100" v-on:click.prevent="registerUser">Register</button>
            </form>
            <div class="text-center mt-3">
                <small>Already have an account? <a href="login.html">Login</a></small>
            </div>
        </div>
    </div>
</template>

<script setup>
import { ref, reactive } from 'vue';
const api = 'http://127.0.0.1:5000'
let form = reactive({
    firstName: "",
    lastName: "",
    email: "",
    phoneNo: "",
    password: "",
    role: "",

})
async function registerUser() {
    console.log(form)
    let response = await fetch(api + '/register', {
        method: 'POST',
        headers: {
            "Content-Type": "application/json",
            "x-api-key": "iitm-placement-portal-project"
        },
        body: JSON.stringify(form)
    })
    if (response.ok) {
        alert("Registration successful!");
        form = reactive({
            firstName: "",
            lastName: "",
            email: "",
            phoneNo: "",
            password: "",
            role: "",

        })
    } else {
        alert("Registration failed. Please try again.");
    }
}

console.log(form)

</script>