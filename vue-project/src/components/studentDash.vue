<template>
    <div class="container my-4" id="student-dashboard-view">
        <div class="d-flex justify-content-between align-items-center mb-4">
            <div>
                <h2 class="h3 mb-1 text-gray-800 fw-bold">Welcome back, Rahul!</h2>
                <p class="text-muted mb-0">Here is the status of your campus placement journey.</p>
            </div>
            <button class="btn btn-primary shadow-sm">
                Browse Drives
            </button>
        </div>

        <div class="row g-4 mb-4">
            <div class="col-xl-3 col-md-6">
                <div class="card shadow-sm border-0 dashboard-stat-card py-2">
                    <div class="card-body">
                        <div class="row align-items-center">
                            <div class="col">
                                <div class="text-xs fw-bold text-primary text-uppercase mb-1">Total Applied</div>
                                <div class="h3 mb-0 fw-bold text-dark">8</div>
                            </div>
                            <div class="col-auto">
                                <span class="fs-2 text-muted opacity-50">📤</span>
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
                                <div class="h3 mb-0 fw-bold text-dark">3</div>
                            </div>
                            <div class="col-auto">
                                <span class="fs-2 text-muted opacity-50">⏳</span>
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
                                <div class="text-xs fw-bold text-success text-uppercase mb-1">Offers Received</div>
                                <div class="h3 mb-0 fw-bold text-dark">1</div>
                            </div>
                            <div class="col-auto">
                                <span class="fs-2 text-muted opacity-50">🎉</span>
                            </div>
                        </div>
                    </div>
                </div>
            </div>

            <div class="col-xl-3 col-md-6">
                <div class="card shadow-sm border-0 dashboard-stat-card border-left-purple py-2">
                    <div class="card-body">
                        <div class="row align-items-center">
                            <div class="col">
                                <div class="text-xs fw-bold text-purple text-uppercase mb-1" style="color: #6f42c1;">
                                    Open Drives</div>
                                <div class="h3 mb-0 fw-bold text-dark">5</div>
                            </div>
                            <div class="col-auto">
                                <span class="fs-2 text-muted opacity-50">📢</span>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>

        <div class="row g-4">
            <div class="col-lg-8">
                <div class="card shadow-sm border-0 mb-4 h-100">
                    <div
                        class="card-header bg-white border-bottom py-3 d-flex justify-content-between align-items-center">
                        <h5 class="mb-0 fw-bold">My Applications</h5>
                        <a href="#" class="text-decoration-none text-sm">View History</a>
                    </div>
                    <div class="card-body p-0">
                        <div class="table-responsive">
                            <table class="table table-hover align-middle mb-0">
                                <thead class="table-light">
                                    <tr>
                                        <th scope="col" class="ps-4">Company & Role</th>
                                        <th scope="col">Applied On</th>
                                        <th scope="col">Status</th>
                                        <th scope="col" class="text-end pe-4">Action</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    <tr>
                                        <td class="ps-4">
                                            <div class="fw-bold">TechNova Solutions</div>
                                            <div class="text-muted small">Software Development Engineer</div>
                                        </td>
                                        <td>12 Aug 2026</td>
                                        <td><span class="badge rounded-pill bg-warning text-dark">Shortlisted</span>
                                        </td>
                                        <td class="text-end pe-4">
                                            <button class="btn btn-sm btn-outline-secondary">Details</button>
                                        </td>
                                    </tr>
                                    <tr>
                                        <td class="ps-4">
                                            <div class="fw-bold">Global Finance Inc.</div>
                                            <div class="text-muted small">Data Analyst</div>
                                        </td>
                                        <td>10 Aug 2026</td>
                                        <td><span class="badge rounded-pill bg-info text-dark">Applied</span></td>
                                        <td class="text-end pe-4">
                                            <button class="btn btn-sm btn-outline-secondary">Details</button>
                                        </td>
                                    </tr>
                                    <tr>
                                        <td class="ps-4">
                                            <div class="fw-bold">Alpha Systems</div>
                                            <div class="text-muted small">Frontend Developer</div>
                                        </td>
                                        <td>05 Aug 2026</td>
                                        <td><span class="badge rounded-pill bg-danger">Rejected</span></td>
                                        <td class="text-end pe-4">
                                            <button class="btn btn-sm btn-outline-secondary">Details</button>
                                        </td>
                                    </tr>
                                    <tr>
                                        <td class="ps-4">
                                            <div class="fw-bold">Innovatech</div>
                                            <div class="text-muted small">SDE - 1</div>
                                        </td>
                                        <td>28 Jul 2026</td>
                                        <td><span class="badge rounded-pill bg-success">Selected</span></td>
                                        <td class="text-end pe-4">
                                            <button class="btn btn-sm btn-success">View Offer</button>
                                        </td>
                                    </tr>
                                </tbody>
                            </table>
                        </div>
                    </div>
                </div>
            </div>

            <div class="col-lg-4">
                <div class="card shadow-sm border-0 mb-4 h-100">
                    <div class="card-header bg-white border-bottom py-3">
                        <h5 class="mb-0 fw-bold">Eligible Drives</h5>
                    </div>
                    <div class="card-body p-0">
                        <div class="list-group list-group-flush">
                            <div class="list-group-item p-3">
                                <div class="d-flex justify-content-between align-items-center mb-1">
                                    <h6 class="mb-0 fw-bold">CloudOps Engineer</h6>
                                    <span class="badge bg-danger">Closes in 2d</span>
                                </div>
                                <p class="text-muted small mb-2">Amazon Web Services</p>
                                <button class="btn btn-sm btn-primary w-100">Apply Now</button>
                            </div>
                            <div class="list-group-item p-3">
                                <div class="d-flex justify-content-between align-items-center mb-1">
                                    <h6 class="mb-0 fw-bold">Business Analyst</h6>
                                    <span class="badge bg-secondary">Closes in 5d</span>
                                </div>
                                <p class="text-muted small mb-2">McKinsey & Co.</p>
                                <button class="btn btn-sm btn-primary w-100">Apply Now</button>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>
</template>

<script setup>
import { onMounted, ref } from 'vue'
const data = ref({});
const api = "http://localhost:5000"
async function fetch_data() {
    let response = await fetch(api + '/student/dashboard', {
        method: "GET",
        credentials: "include",
        headers: {
            "x-api-key": "iitm-placement-portal-project"
        },
    })
    data.value = await response.json()
    console.log(data.value)
    
}

onMounted(() => {
    fetch_data();
})


</script>