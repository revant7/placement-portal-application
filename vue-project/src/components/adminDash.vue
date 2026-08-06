<template>
    <div class="container my-4" id="admin-dashboard-view">
        <div class="d-flex justify-content-between align-items-center mb-4">
            <div>
                <h2 class="h3 mb-1 text-gray-800 fw-bold">Admin Control Center</h2>
                <p class="text-muted mb-0">System overview, approvals, and placement statistics.</p>
            </div>
            <button class="btn btn-primary shadow-sm">
                <span class="me-1">📊</span> Generate Monthly Report
            </button>
        </div>

        <div class="row g-4 mb-4">
            <div class="col-xl-3 col-md-6">
                <div class="card shadow-sm border-0 dashboard-stat-card py-2">
                    <div class="card-body">
                        <div class="row align-items-center">
                            <div class="col">
                                <div class="text-xs fw-bold text-primary text-uppercase mb-1">Registered Students</div>
                                <div class="h3 mb-0 fw-bold text-dark">1,245</div>
                            </div>
                            <div class="col-auto">
                                <span class="fs-2 text-muted opacity-50">🎓</span>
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
                                <div class="text-xs fw-bold text-success text-uppercase mb-1">Onboarded Companies</div>
                                <div class="h3 mb-0 fw-bold text-dark">48</div>
                            </div>
                            <div class="col-auto">
                                <span class="fs-2 text-muted opacity-50">🏢</span>
                            </div>
                        </div>
                    </div>
                </div>
            </div>

            <div class="col-xl-3 col-md-6">
                <div class="card shadow-sm border-0 dashboard-stat-card border-left-info py-2"
                    style="border-left-color: #0dcaf0;">
                    <div class="card-body">
                        <div class="row align-items-center">
                            <div class="col">
                                <div class="text-xs fw-bold text-info text-uppercase mb-1">Total Placement Drives</div>
                                <div class="h3 mb-0 fw-bold text-dark">112</div>
                            </div>
                            <div class="col-auto">
                                <span class="fs-2 text-muted opacity-50">💼</span>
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
                                <div class="text-xs fw-bold text-warning text-uppercase mb-1">Pending Approvals</div>
                                <div class="h3 mb-0 fw-bold text-dark">7</div>
                            </div>
                            <div class="col-auto">
                                <span class="fs-2 text-muted opacity-50">⚠️</span>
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
                        <h5 class="mb-0 fw-bold text-danger">Action Required: Pending Approvals</h5>
                        <span class="badge bg-danger rounded-pill">7 Pending</span>
                    </div>
                    <div class="card-body p-0">
                        <div class="table-responsive">
                            <table class="table table-hover align-middle mb-0">
                                <thead class="table-light">
                                    <tr>
                                        <th scope="col" class="ps-4">Request Type</th>
                                        <th scope="col">Entity Details</th>
                                        <th scope="col">Date Submitted</th>
                                        <th scope="col" class="text-end pe-4">Actions</th>
                                    </tr>
                                </thead>
                                <tbody>>
                                    <tr>
                                        <td class="ps-4">
                                            <span class="badge bg-purple text-dark border"
                                                style="background-color: #e2d9f3;">Company Registration</span>
                                        </td>
                                        <td>
                                            <div class="fw-bold">Nexus Tech Innovations</div>
                                            <div class="text-muted small">hr@nexustech.com</div>
                                        </td>
                                        <td>02 Aug 2026</td>
                                        <td class="text-end pe-4">
                                            <button class="btn btn-sm btn-success me-1">Approve</button>
                                            <button class="btn btn-sm btn-outline-danger">Reject</button>
                                        </td>
                                    </tr>
                                    <tr>
                                        <td class="ps-4">
                                            <span class="badge bg-light text-dark border">New Placement Drive</span>
                                        </td>
                                        <td>
                                            <div class="fw-bold">Software Development Engineer</div>
                                            <div class="text-muted small">TechNova Solutions</div>
                                        </td>
                                        <td>01 Aug 2026</td>
                                        <td class="text-end pe-4">
                                            <button class="btn btn-sm btn-success me-1">Approve</button>
                                            <button class="btn btn-sm btn-outline-danger">Reject</button>
                                        </td>
                                    </tr>
                                    <tr>
                                        <td class="ps-4">
                                            <span class="badge bg-light text-dark border">New Placement Drive</span>
                                        </td>
                                        <td>
                                            <div class="fw-bold">Marketing Intern</div>
                                            <div class="text-muted small">Global Finance Inc.</div>
                                        </td>
                                        <td>31 Jul 2026</td>
                                        <td class="text-end pe-4">
                                            <button class="btn btn-sm btn-success me-1">Approve</button>
                                            <button class="btn btn-sm btn-outline-danger">Reject</button>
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
                        <h5 class="mb-0 fw-bold">Directory Search</h5>
                    </div>
                    <div class="card-body">
                        <p class="text-muted small mb-3">Search for companies, students, or placement drives to view
                            details or manage access.</p>

                        <div class="input-group mb-4">
                            <input type="text" class="form-control search-bar-admin"
                                placeholder="Search ID, Name, Email...">
                            <button class="btn btn-primary" type="button">🔍</button>
                        </div>
                        <h6 class="fw-bold mb-3">Quick Links</h6>
                        <div class="d-grid gap-2">
                            <router-link :to="{ name: 'admin_students' }"
                                class="btn btn-light text-start border d-flex justify-content-between align-items-center">
                                <span>👥 Manage Students</span>
                                <span class="text-muted">➔</span>
                            </router-link>
                            <router-link :to="{ name: 'admin_companies' }"
                                class="btn btn-light text-start border d-flex justify-content-between align-items-center">
                                <span>🏢 Manage Companies</span>
                                <span class="text-muted">➔</span>
                            </router-link>
                            <router-link :to="{ name: 'admin_drives' }"
                                class="btn btn-light text-start border d-flex justify-content-between align-items-center">
                                <span>💼 All Placement Drives</span>
                                <span class="text-muted">➔</span>
                            </router-link>
                            <router-link :to="{ name: 'admin_applications' }"
                                class="btn btn-light text-start border d-flex justify-content-between align-items-center">
                                <span>💼 All Applications</span>
                                <span class="text-muted">➔</span>
                            </router-link>
                        </div>
                    </div>
                </div>
            </div>
        </div>
        <div class="card shadow-sm border-0 mb-4">
            <div class="card-header bg-white border-bottom py-3 d-flex justify-content-between align-items-center">
                <h5 class="mb-0 fw-bold">Recent System Activity</h5>
                <div class="btn-group">
                    <button class="btn btn-sm btn-outline-secondary active">All</button>
                    <button class="btn btn-sm btn-outline-secondary">Companies</button>
                    <button class="btn btn-sm btn-outline-secondary">Students</button>
                </div>
            </div>
            <div class="card-body p-0">
                <div class="table-responsive">
                    <table class="table table-hover align-middle mb-0">
                        <thead class="table-light">
                            <tr>
                                <th scope="col" class="ps-4">User / Entity</th>
                                <th scope="col">Role</th>
                                <th scope="col">Account Status</th>
                                <th scope="col">Last Active</th>
                                <th scope="col" class="text-end pe-4">Administration</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr>
                                <td class="ps-4">
                                    <div class="fw-bold">TechNova Solutions</div>
                                    <div class="text-muted small">technova.example.com</div>
                                </td>
                                <td><span class="badge bg-secondary">Company</span></td>
                                <td><span class="badge rounded-pill bg-success">Active</span></td>
                                <td>Today, 10:45 AM</td>
                                <td class="text-end pe-4">
                                    <button class="btn btn-outline-warning action-icon-btn me-1"
                                        title="Deactivate Account">⏸️</button>
                                    <button class="btn btn-outline-dark action-icon-btn"
                                        title="Blacklist Company">🚫</button>
                                </td>
                            </tr>
                            <tr>
                                <td class="ps-4">
                                    <div class="fw-bold">Rahul Sharma</div>
                                    <div class="text-muted small">CSE • Class of 2026</div>
                                </td>
                                <td><span class="badge bg-primary">Student</span></td>
                                <td><span class="badge rounded-pill bg-success">Active</span></td>
                                <td>Today, 09:12 AM</td>
                                <td class="text-end pe-4">
                                    <button class="btn btn-outline-warning action-icon-btn me-1"
                                        title="Deactivate Account">⏸️</button>
                                    <button class="btn btn-outline-dark action-icon-btn"
                                        title="Blacklist Student">🚫</button>
                                </td>
                            </tr>
                            <tr>
                                <td class="ps-4">
                                    <div class="fw-bold">FraudulentCorp Inc.</div>
                                    <div class="text-muted small">fake-email@test.com</div>
                                </td>
                                <td><span class="badge bg-secondary">Company</span></td>
                                <td><span class="badge rounded-pill bg-dark">Blacklisted</span></td>
                                <td>20 Jul 2026</td>
                                <td class="text-end pe-4">
                                    <button class="btn btn-outline-success btn-sm">Remove Blacklist</button>
                                </td>
                            </tr>
                        </tbody>
                    </table>
                </div>
            </div>
        </div>
    </div>
</template>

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

.border-left-danger {
    border-left-color: #dc3545;
}

.action-icon-btn {
    width: 32px;
    height: 32px;
    padding: 0;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    border-radius: 4px;
}

.search-bar-admin {
    background-color: #f8f9fc;
    border: 1px solid #e3e6f0;
}
</style>