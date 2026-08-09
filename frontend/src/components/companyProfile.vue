<template>
    <div class="container my-4" id="company-profile-view">
        <div class="d-flex justify-content-between align-items-center mb-4">
            <h2 class="h3 mb-0 text-gray-800 fw-bold">Company Profile</h2>
            <button class="btn btn-outline-primary shadow-sm">
                <span class="me-1">✏️</span> Edit Profile
            </button>
        </div>
        <div class="row g-4" v-if="data.profile">
            <div class="col-lg-4">
                <div class="card shadow-sm border-0 text-center mb-4">
                    <div class="card-body pt-5 pb-4">
                        <div class="avatar-placeholder mx-auto mb-3 shadow-sm">
                            TN
                        </div>
                        <h4 class="fw-bold mb-1">{{ data.profile.companyName }}</h4>
                        <p class="text-muted mb-3">Enterprise Software</p>
                        <span class="badge bg-success mb-3 px-3 py-2 rounded-pill shadow-sm">
                            Verified Partner
                        </span>
                        <ul class="list-group list-group-flush text-start mt-3 border-top pt-3">
                            <li class="list-group-item px-0 d-flex justify-content-between align-items-center border-0">
                                <span class="text-muted">Account Status</span>
                                <span class="fw-bold text-success">Approved</span>
                            </li>
                            <li class="list-group-item px-0 d-flex justify-content-between align-items-center border-0">
                                <span class="text-muted">Member Since</span>
                                <span class="fw-bold">Aug 2024</span>
                            </li>
                        </ul>
                    </div>
                </div>
            </div>
            <div class="col-lg-8">
                <div class="card shadow-sm border-0 mb-4">
                    <div class="card-header bg-white border-bottom py-3">
                        <h5 class="mb-0 fw-bold">About the Company</h5>
                    </div>
                    <div class="card-body">
                        <p class="mb-0 text-secondary" style="line-height: 1.7;">
                            {{ data.profile.description }}
                        </p>
                    </div>
                </div>
                <div class="card shadow-sm border-0">
                    <div class="card-header bg-white border-bottom py-3">
                        <h5 class="mb-0 fw-bold">Contact Information</h5>
                    </div>
                    <div class="card-body">
                        <div class="row mb-3">
                            <div class="col-sm-3 text-muted fw-semibold">HR Contact</div>
                            <div class="col-sm-9 fw-medium">{{ data.profile.hrName }} {{ data.profile.hrContact }}</div>
                        </div>
                        <hr class="text-muted opacity-25">
                        <div class="row mb-3">
                            <div class="col-sm-3 text-muted fw-semibold">Official Email</div>
                            <div class="col-sm-9">campus@technova.example.com</div>
                        </div>
                        <hr class="text-muted opacity-25">
                        <div class="row mb-3">
                            <div class="col-sm-3 text-muted fw-semibold">Website</div>
                            <div class="col-sm-9">
                                <a :href="data.profile.website" target="_blank" class="text-decoration-none">{{ data.profile.website }}</a>
                            </div>
                        </div>
                        <hr class="text-muted opacity-25">
                        <div class="row mb-0">
                            <div class="col-sm-3 text-muted fw-semibold">Headquarters</div>
                            <div class="col-sm-9">{{ data.profile.address }}</div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>
</template>

<script setup>
import { onMounted, ref } from 'vue';
import { api } from '@/auth';
const data = ref({});

async function loadProfile() {
    const response = await fetch(api+'/company/profile',
        {
            credentials: 'include',
            method: 'GET'
        })
    const fetched_data = await response.json()
    if (response.ok){
        data.value = fetched_data
        console.log(fetched_data)
    } else {
        console.log(fetched_data)
    }
}

onMounted(() => {
    loadProfile();
})

</script>