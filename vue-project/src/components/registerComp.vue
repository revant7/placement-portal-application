<template>
    <div class="container d-flex justify-content-center py-2">
        <div class="card shadow p-4" style="width: 400px;">
            <h3 class="text-center mb-3">Register</h3>
            <form>
                <div class="mb-3">
                    <label class="form-label">Company Name</label>
                    <input type="text" class="form-control" placeholder="Company name" v-model="company.companyName">
                </div>
                <div class="mb-3">
                    <label class="form-label">Description</label>
                    <input type="text" class="form-control" placeholder="Company description" v-model="company.description">
                </div>
                <div class="mb-3">
                    <label class="form-label">HR Name</label>
                    <input type="text" class="form-control" placeholder="HR name" v-model="company.hrName">
                </div>
                <div class="mb-3">
                    <label class="form-label">HR Contact</label>
                    <input type="text" class="form-control" placeholder="HR contact" v-model="company.hrContact">
                </div>
                <div class="mb-3">
                    <label class="form-label">Address</label>
                    <input type="text" class="form-control" placeholder="123 Main St" v-model="company.address">
                </div>
                <div class="mb-3">
                    <label class="form-label">Website</label>
                    <input type="text" class="form-control" placeholder="www.company.com" v-model="company.website">
                </div>
                <button class="btn btn-success w-100" type="button" v-on:click="emit('submit')">Register</button>
            </form>
        </div>
    </div>
</template>

<script setup>
const company = defineModel()
const emit = defineEmits(['submit'])
</script>