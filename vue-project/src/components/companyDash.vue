<template>
    <div class="container my-4" id="company-dashboard-view">
        <div class="d-flex justify-content-between align-items-center mb-4">
            <div>
                <h2 class="h3 mb-1 text-gray-800 fw-bold">Welcome back, TechNova!</h2>
                <p class="text-muted mb-0">Here is what's happening with your placement drives today.</p>
            </div>
            <router-link :to="{ name: 'company_create_drive' }"><button class="btn btn-primary shadow-sm">
                + Create New Drive
            </button></router-link>
        </div>
        <div class="row g-4 mb-4">
            <div class="col-xl-3 col-md-6">
                <div class="card shadow-sm border-0 dashboard-stat-card py-2">
                    <div class="card-body">
                        <div class="row align-items-center">
                            <div class="col">
                                <div class="text-xs fw-bold text-primary text-uppercase mb-1">Total Drives</div>
                                <div class="h3 mb-0 fw-bold text-dark">12</div>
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
                                <div class="h3 mb-0 fw-bold text-dark">3</div>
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
                                <div class="h3 mb-0 fw-bold text-dark">458</div>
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
                                <div class="h3 mb-0 fw-bold text-dark">42</div>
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
                        <tbody>
                            <tr>
                                <td class="ps-4">
                                    <div class="fw-bold">Software Development Engineer</div>
                                    <div class="text-muted small">ID: DRV-2026-001</div>
                                </td>
                                <td>2026 | CSE, IT</td>
                                <td><span class="badge bg-light text-dark border">145 Applied</span></td>
                                <td><span class="badge rounded-pill bg-success">Active</span></td>
                                <td class="text-end pe-4">
                                    <router-link :to="{ name: 'company_review_drive', params: {id: '1'} }"></router-link><button class="btn btn-sm btn-outline-primary me-1">Review</button>
                                </td>
                            </tr>
                            <tr>
                                <td class="ps-4">
                                    <div class="fw-bold">Data Science Intern</div>
                                    <div class="text-muted small">ID: DRV-2026-002</div>
                                </td>
                                <td>2027 | All Branches</td>
                                <td><span class="badge bg-light text-dark border">89 Applied</span></td>
                                <td><span class="badge rounded-pill bg-success">Active</span></td>
                                <td class="text-end pe-4">
                                    <button class="btn btn-sm btn-outline-primary me-1">Review</button>
                                </td>
                            </tr>
                            <tr>
                                <td class="ps-4">
                                    <div class="fw-bold">Product Manager</div>
                                    <div class="text-muted small">ID: DRV-2025-014</div>
                                </td>
                                <td>2025 | MBA, CSE</td>
                                <td><span class="badge bg-light text-dark border">224 Applied</span></td>
                                <td><span class="badge rounded-pill bg-secondary">Closed</span></td>
                                <td class="text-end pe-4">
                                    <button class="btn btn-sm btn-outline-secondary me-1">Results</button>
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
import { ref, onMounted, compile } from 'vue';
import { api } from '@/auth';
const drives = ref({})

async function loadDrives() {
    const response = await fetch(api+'/company/dashboard', {
        method: 'GET', 
        credentials: 'include',
    })
    const fetched_data = await response.json()
    if (response.ok){
        drives.value = fetched_data.drives;
    } 
    console.log(drives.value)
}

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