<template>
    <div class="container d-flex justify-content-center py-2">
        <div class="card shadow p-4" style="width: 400px;">
            <h3 class="text-center mb-3">Register</h3>
            <form>
                <div class="mb-3">
                    <label class="form-label">First Name</label>
                    <input type="text" class="form-control" placeholder="John" v-model="student.firstName">
                </div>
                <div class="mb-3">
                    <label class="form-label">Last Name</label>
                    <input type="text" class="form-control" placeholder="Doe" v-model="student.lastName">
                </div>
                <div class="mb-3">
                    <label class="form-label">Phone Number</label>
                    <input type="text" class="form-control" placeholder="9999XXXXXX" v-model="student.phoneNo">
                </div>
                <div class="mb-3">
                    <label class="form-label">Bio</label>
                    <input type="text" class="form-control" placeholder="John" v-model="student.bio">
                </div>
                <div class="mb-3">
                    <label class="form-label">Course</label>
                    <input type="text" class="form-control" placeholder="John" v-model="student.course">
                </div>
                <div class="mb-3">
                    <label class="form-label">Branch</label>
                    <input type="text" class="form-control" placeholder="John" v-model="student.branch">
                </div>
                <div class="mb-3">
                    <label class="form-label">CGPA</label>
                    <input type="number" class="form-control" placeholder="John" v-model="student.cgpa">
                </div>
                <div class="mb-3">
                    <label class="form-label">Expected Graduation</label>
                    <input type="date" class="form-control" placeholder="John" v-model="student.expectedGraduation">
                </div>
                <div class="mb-3">
                    <label class="form-label">Date of Birth</label>
                    <input type="date" class="form-control" placeholder="John" v-model="student.dateOfBirth">
                </div>
                <div class="mb-3">
                    <label class="form-label">Gender</label>
                    <input type="radio" class="form-check-input" name="gender" value="male" v-model="student.gender">
                    <label class="form-check-label">Male</label>
                    <input type="radio" class="form-check-input" name="gender" value="female" v-model="student.gender">
                    <label class="form-check-label">Female</label>
                </div>
                <div class="mb-3">
                    <label class="form-label">Address</label>
                    <input type="text" class="form-control" placeholder="John" v-model="student.address">
                </div>
                <div class="mb-3">
                    <label class="form-label">Resume</label>
                    <input type="file" accept=".pdf,.doc,.docx" class="form-control" placeholder="Resume"
                        v-on:change="(e) => { student.resume = e.target.files[0] }">
                </div>
                <button class="btn btn-success w-100" type="button" v-on:click="emit('submit')">Register</button>
            </form>
        </div>
    </div>
</template>

<script setup>
const student = defineModel()
const emit = defineEmits(['submit'])
</script>