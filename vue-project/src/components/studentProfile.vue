<template>
    <div class="container my-4" id="student-profile-view">
        <div class="d-flex justify-content-between align-items-center mb-4">
            <h2 class="h3 mb-0 text-gray-800 fw-bold">My Profile</h2>
            <button class="btn btn-outline-primary shadow-sm">
                <span class="me-1">✏️</span> Edit Profile
            </button>
        </div>
        <div class="row g-4">
            <div class="col-lg-4">
                <div class="card shadow-sm border-0 text-center mb-4">
                    <div class="card-body pt-5 pb-4">
                        <div class="avatar-placeholder mx-auto mb-3 shadow-sm">
                            RS
                        </div>
                        <h4 class="fw-bold mb-1">Rahul Sharma</h4>
                        <p class="text-muted mb-3">Computer Science Engineering</p>
                        <span class="badge bg-primary mb-3 px-3 py-2 rounded-pill shadow-sm">
                            Class of 2026
                        </span>

                        <div class="mt-4 text-start">
                            <h6 class="fw-bold mb-2">Current Resume</h6>
                            <div
                                class="resume-box p-3 rounded d-flex align-items-center justify-content-between cursor-pointer">
                                <div class="d-flex align-items-center">
                                    <span class="fs-4 me-2">📄</span>
                                    <div>
                                        <div class="fw-medium text-dark" style="font-size: 0.9rem;">
                                            Rahul_Sharma_Resume.pdf</div>
                                        <div class="text-muted" style="font-size: 0.75rem;">Updated 2 weeks ago</div>
                                    </div>
                                </div>
                                <button class="btn btn-sm btn-outline-secondary border-0">⬇️</button>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
            <div class="col-lg-8">
                <div class="card shadow-sm border-0 mb-4">
                    <div class="card-header bg-white border-bottom py-3">
                        <h5 class="mb-0 fw-bold">Professional Summary</h5>
                    </div>
                    <div class="card-body">
                        <p class="mb-0 text-secondary" style="line-height: 1.7;">
                            Passionate Computer Science student with a strong foundation in data structures, algorithms,
                            and web development. Experienced in building full-stack applications using Python, Flask,
                            and Vue.js. Active competitive programmer and open-source contributor seeking software
                            engineering roles where I can build scalable systems.
                        </p>
                    </div>
                </div>
                <div class="card shadow-sm border-0 mb-4">
                    <div class="card-header bg-white border-bottom py-3">
                        <h5 class="mb-0 fw-bold">Academic Information</h5>
                    </div>
                    <div class="card-body">
                        <div class="row mb-3">
                            <div class="col-sm-3 text-muted fw-semibold">Degree & Branch</div>
                            <div class="col-sm-9 fw-medium">B.Tech - Computer Science Engineering (CSE)</div>
                        </div>
                        <hr class="text-muted opacity-25">
                        <div class="row mb-3">
                            <div class="col-sm-3 text-muted fw-semibold">Current CGPA</div>
                            <div class="col-sm-9 fw-bold text-success">8.75 / 10.0</div>
                        </div>
                        <hr class="text-muted opacity-25">
                        <div class="row mb-0">
                            <div class="col-sm-3 text-muted fw-semibold">Graduation Year</div>
                            <div class="col-sm-9">2026</div>
                        </div>
                    </div>
                </div>
                <div class="card shadow-sm border-0">
                    <div class="card-header bg-white border-bottom py-3">
                        <h5 class="mb-0 fw-bold">Contact Details</h5>
                    </div>
                    <div class="card-body">
                        <div class="row mb-3">
                            <div class="col-sm-3 text-muted fw-semibold">Email Address</div>
                            <div class="col-sm-9">rahul.sharma26@institute.edu</div>
                        </div>
                        <hr class="text-muted opacity-25">
                        <div class="row mb-0">
                            <div class="col-sm-3 text-muted fw-semibold">Phone Number</div>
                            <div class="col-sm-9">+91 98765 43210</div>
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
    const response = await fetch(api+'/student/profile',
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