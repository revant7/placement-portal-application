<template>
    <div class="container my-4" id="company-dashboard-view">
        <div class="d-flex justify-content-between align-items-center mb-4">
            <div>
                <h2 class="h3 mb-1 text-gray-800 fw-bold">Welcome back, {{ company.companyName || 'Company' }}!</h2>
                <p class="text-muted mb-0">Here is what's happening with your placement drives today.</p>
                <span class="badge mt-2" :class="company.approvalStatus === 'Approved' ? 'bg-success' : 'bg-warning text-dark'">
                    {{ company.approvalStatus || 'Pending' }}
                </span>
            </div>
            <router-link v-if="company.approvalStatus === 'Approved'" :to="{ name: 'company_create_drive' }"><button class="btn btn-primary shadow-sm">
                    + Create New Drive
                </button></router-link>
            <button v-else class="btn btn-primary shadow-sm" disabled>
                + Create New Drive
            </button>
        </div>
        <div class="row g-4 mb-4">
            <div class="col-xl-3 col-md-6">
                <div class="card shadow-sm border-0 dashboard-stat-card py-2">
                    <div class="card-body">
                        <div class="row align-items-center">
                            <div class="col">
                                <div class="text-xs fw-bold text-primary text-uppercase mb-1">Total Drives</div>
                                <div class="h3 mb-0 fw-bold text-dark">{{ drives.length }}</div>
                            </div>
                            <div class="col-auto">
                                <span class="fs-2 text-muted opacity-50">🏢</span>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
            <div class="col-xl-3 col-md-6">
                <div class="card shadow-sm border-0 dashboard-stat-card border-left-success py-2">
                    <div class="card-body">
                        <div class="row align-items-center">
                            <div class="col">
                                <div class="text-xs fw-bold text-success text-uppercase mb-1">Active Drives</div>
                                <div class="h3 mb-0 fw-bold text-dark">{{ activeDrivesCount }}</div>
                            </div>
                            <div class="col-auto">
                                <span class="fs-2 text-muted opacity-50">🟢</span>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
            <div class="col-xl-3 col-md-6">
                <div class="card shadow-sm border-0 dashboard-stat-card border-left-info py-2">
                    <div class="card-body">
                        <div class="row align-items-center">
                            <div class="col">
                                <div class="text-xs fw-bold text-info text-uppercase mb-1">Total Applicants</div>
                                <div class="h3 mb-0 fw-bold text-dark">{{ totalApplications }}</div>
                            </div>
                            <div class="col-auto">
                                <span class="fs-2 text-muted opacity-50">📄</span>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
            <div class="col-xl-3 col-md-6">
                <div class="card shadow-sm border-0 dashboard-stat-card border-left-warning py-2">
                    <div class="card-body">
                        <div class="row align-items-center">
                            <div class="col">
                                <div class="text-xs fw-bold text-warning text-uppercase mb-1">Shortlisted</div>
                                <div class="h3 mb-0 fw-bold text-dark">{{ shortlistedStudents }}</div>
                            </div>
                            <div class="col-auto">
                                <span class="fs-2 text-muted opacity-50">⭐</span>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
        <div class="card shadow-sm border-0 mb-4">
            <div class="card-header bg-white border-bottom py-3 d-flex justify-content-between align-items-center">
                <h5 class="mb-0 fw-bold">Recent Placement Drives</h5>
                <a href="#" class="text-decoration-none text-sm">View All</a>
            </div>
            <div class="card-body p-0">
                <div class="table-responsive">
                    <table class="table table-hover align-middle mb-0">
                        <thead class="table-light">
                            <tr>
                                <th scope="col" class="ps-4">Job Title</th>
                                <th scope="col">Target Batch</th>
                                <th scope="col">Applicants</th>
                                <th scope="col">Status</th>
                                <th scope="col" class="text-end pe-4">Actions</th>
                            </tr>
                        </thead>
                        <tbody v-if="drives.length > 0">
                            <tr v-for="drive in drives">
                                <td class="ps-4">
                                    <div class="fw-bold text-dark">{{ drive.title }}</div>
                                    <div class="d-flex gap-2 mt-1">
                                        <span
                                            class="badge bg-light text-secondary border border-secondary-subtle fw-normal">
                                            💼 {{ drive.job_type }}
                                        </span>
                                        <span
                                            class="badge bg-light text-secondary border border-secondary-subtle fw-normal">
                                            📍 {{ drive.locations }}
                                        </span>
                                        <span
                                            class="badge bg-light text-success border border-success-subtle fw-normal">
                                            💰 {{ drive.ctc }}
                                        </span>
                                    </div>
                                </td>
                                <td>{{ drive.eligible_year }} | {{ drive.eligible_branches }}</td>
                                <td><span class="badge bg-light text-dark border">{{ drive.applications }}</span></td>
                                <td><span class="badge rounded-pill bg-success">{{ drive.status }}</span></td>
                                <td class="text-end pe-4">
                                    <router-link
                                        :to="{ name: 'company_review_drive', params: { id: drive.id } }"><button
                                            class="btn btn-sm btn-outline-primary me-1">Review</button></router-link>
                                </td>
                            </tr>
                        </tbody>
                    </table>
                </div>
            </div>
        </div>
    </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue';
import { api } from '@/auth';
const drives = ref([])
const company = ref({})

async function loadDrives() {
    const response = await fetch(api + '/company/dashboard', {
        method: 'GET',
        credentials: 'include',
    })
    const fetched_data = await response.json()
    if (response.ok) {
        company.value = fetched_data.company;
        drives.value = fetched_data.drives;
    }
    console.log(drives.value)
}
const activeDrivesCount = computed(() => {
    return drives.value.filter(drive => drive.status === 'Active').length
})

const totalApplications = computed(() => {
    const total = drives.value.reduce((sum, drive) => {
        const count = Number(drive.applications) || 0;
        return sum + count;
    }, 0);
    return total.toFixed(0);
});

// const shortlistedStudents = computed(() => {
//     return drives.value.reduce((total, drive) => total + drive.applications.filter(student => student.status === 'Shortlisted').length, 0).toFixed(0)
// })  

const shortlistedStudents = 0

onMounted(() => {
    loadDrives();
})

</script>






<style scoped>
.dashboard-stat-card {
    transition: transform 0.2s ease, box-shadow 0.2s ease;
    border-left: 4px solid #0d6efd;
}

.dashboard-stat-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 .5rem 1rem rgba(0, 0, 0, .15) !important;
}

.border-left-success {
    border-left-color: #198754;
}

.border-left-warning {
    border-left-color: #ffc107;
}

.border-left-info {
    border-left-color: #0dcaf0;
}

.avatar-placeholder {
    width: 100px;
    height: 100px;
    background-color: #e9ecef;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 2rem;
    font-weight: bold;
    color: #6c757d;
    border-radius: 50%;
}
</style>
