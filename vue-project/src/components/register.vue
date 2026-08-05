<template>
    <div class="container d-flex justify-content-center py-5">
        <div class="card shadow p-4" style="width: 400px;" v-if="step === 1">
            <h3 class="text-center mb-3">Register</h3>
            <form>
                <div class="mb-3">
                    <label class="form-label">Email</label>
                    <input type="email" class="form-control" placeholder="name@example.com" v-model="form.email">
                </div>
                <div class="mb-3">
                    <label class="form-label">Password</label>
                    <input type="password" class="form-control" placeholder="Enter a password" v-model="form.password">
                </div>
                <div class="mb-3">
                    <select class="form-select" v-model="form.role">
                        <option disabled value="">Select Role</option>
                        <option value="company">Company</option>
                        <option value="student">Student</option>
                    </select>
                </div>
                <button class="btn btn-success w-100" v-on:click.prevent="nextStep">Next</button>
            </form>
            <div class="text-center mt-3">
                <small>Already have an account? <a href="login.html">Login</a></small>
            </div>
        </div>
        <div class="py-4 my-4" v-if="step === 2">
            <registerStud v-if="form.role == 'student'" v-model="form.student" v-on:submit="registerUser"></registerStud>
            <RegisterComp v-if="form.role == 'company'" v-model="form.company" v-on:submit="registerUser"></RegisterComp>
        </div>
    </div>
</template>

<script setup>
import { ref, reactive } from 'vue';
import RegisterStud from './registerStud.vue';
import RegisterComp from './registerComp.vue';
    

const api = 'http://localhost:5000'
const step = ref(1)

let form = reactive({
    email: "",
    password: "",
    role: "",

    student: {
        firstName: "",
        lastName: "",
        phoneNo: "",
        bio: "",
        course:"",
        branch: "",
        cgpa: "",
        expectedGraduation: "",
        dateOfBirth: "",
        gender: "",
        address: "",
        resume: "",
        profilePhoto: "",
    },
    company: {
        companyName: "",
        description: "",
        hrName: "",
        hrContact: "",
        address: "",
        website: "",
    }

})
function nextStep() {
    if (!form.role) {
        alert("Please select a Role To Proceed.")
        return
    }
    step.value = 2
}
async function registerUser() {
    const data = new FormData()
    data.append("data", JSON.stringify(form))
    if (form.role === "student"){
        if (form.student.resume) {
            data.append("resume", form.student.resume)
        }
        if (form.student.profilePhoto) {
            data.append("profilePhoto", form.student.profilePhoto)
        }
    }
    
    let response = await fetch(api + '/register', {
        method: 'POST',
        headers: {
            "x-api-key": "iitm-placement-portal-project"
        },
        body: data
    })
    if (response.ok) {
        step.value = 3
    } else {
        alert("Registration failed. Please try again.");
    }
}

console.log(form)

</script>
