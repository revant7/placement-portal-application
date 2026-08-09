<template>
    <div class="container my-4" id="admin-dashboard-view">
        <div class="d-flex justify-content-between align-items-center mb-4">
            <div>
                <h2 class="h3 mb-1 text-gray-800 fw-bold">Admin Control Center</h2>
                <p class="text-muted mb-0">System overview, approvals, and placement statistics.</p>
            </div>
            <button class="btn btn-primary shadow-sm" type="button" @click="fetchDashboardData">
                Refresh Data
            </button>
        </div>

        <div class="row g-4 mb-4">
            <div class="col-xl-3 col-md-6">
                <div class="card shadow-sm border-0 dashboard-stat-card py-2">
                    <div class="card-body">
                        <div class="text-xs fw-bold text-primary text-uppercase mb-1">Registered Students</div>
                        <div class="h3 mb-0 fw-bold text-dark">{{ stats.students }}</div>
                    </div>
                </div>
            </div>
            <div class="col-xl-3 col-md-6">
                <div class="card shadow-sm border-0 dashboard-stat-card border-left-success py-2">
                    <div class="card-body">
                        <div class="text-xs fw-bold text-success text-uppercase mb-1">Onboarded Companies</div>
                        <div class="h3 mb-0 fw-bold text-dark">{{ stats.companies }}</div>
                    </div>
                </div>
            </div>
            <div class="col-xl-3 col-md-6">
                <div class="card shadow-sm border-0 dashboard-stat-card border-left-info py-2">
                    <div class="card-body">
                        <div class="text-xs fw-bold text-info text-uppercase mb-1">Total Placement Drives</div>
                        <div class="h3 mb-0 fw-bold text-dark">{{ stats.drives }}</div>
                    </div>
                </div>
            </div>
            <div class="col-xl-3 col-md-6">
                <div class="card shadow-sm border-0 dashboard-stat-card border-left-warning py-2">
                    <div class="card-body">
                        <div class="text-xs fw-bold text-warning text-uppercase mb-1">Pending Approvals</div>
                        <div class="h3 mb-0 fw-bold text-dark">{{ pendingApprovals.length }}</div>
                    </div>
                </div>
            </div>
        </div>

        <div class="row g-4">
            <div class="col-lg-8">
                <div class="card shadow-sm border-0 mb-4 h-100">
                    <div class="card-header bg-white border-bottom py-3 d-flex justify-content-between align-items-center">
                        <h5 class="mb-0 fw-bold text-danger">Action Required: Pending Approvals</h5>
                        <span class="badge bg-danger rounded-pill">{{ pendingApprovals.length }} Pending</span>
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
                                <tbody v-if="pendingApprovals.length">
                                    <tr v-for="item in pendingApprovals" :key="`${item.type}-${item.id}`">
                                        <td class="ps-4">
                                            <span class="badge bg-light text-dark border">{{ item.label }}</span>
                                        </td>
                                        <td>
                                            <div class="fw-bold">{{ item.title }}</div>
                                            <div class="text-muted small">{{ item.subtitle }}</div>
                                        </td>
                                        <td>{{ formatDateTime(item.date) }}</td>
                                        <td class="text-end pe-4">
                                            <button class="btn btn-sm btn-success me-1" type="button" @click="setApproval(item, 'Approved')">Approve</button>
                                            <button class="btn btn-sm btn-outline-danger" type="button" @click="setApproval(item, 'Rejected')">Reject</button>
                                        </td>
                                    </tr>
                                </tbody>
                                <tbody v-else>
                                    <tr>
                                        <td colspan="4" class="text-center text-muted py-4">No pending approvals.</td>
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
                        <div class="input-group mb-4">
                            <input type="text" class="form-control search-bar-admin" placeholder="Search name, email, role..." v-model="search">
                            <button class="btn btn-primary" type="button">Search</button>
                        </div>
                        <div class="list-group mb-4" v-if="searchResults.length">
                            <router-link v-for="result in searchResults" :key="`${result.role}-${result.id}`" :to="{ name: result.route }" class="list-group-item list-group-item-action">
                                <div class="fw-semibold">{{ result.title }}</div>
                                <div class="text-muted small">{{ result.subtitle }}</div>
                            </router-link>
                        </div>
                        <h6 class="fw-bold mb-3">Quick Links</h6>
                        <div class="d-grid gap-2">
                            <router-link :to="{ name: 'admin_students' }" class="btn btn-light text-start border d-flex justify-content-between align-items-center">
                                <span>Manage Students</span>
                                <span class="text-muted">></span>
                            </router-link>
                            <router-link :to="{ name: 'admin_companies' }" class="btn btn-light text-start border d-flex justify-content-between align-items-center">
                                <span>Manage Companies</span>
                                <span class="text-muted">></span>
                            </router-link>
                            <router-link :to="{ name: 'admin_drives' }" class="btn btn-light text-start border d-flex justify-content-between align-items-center">
                                <span>All Placement Drives</span>
                                <span class="text-muted">></span>
                            </router-link>
                            <router-link :to="{ name: 'admin_applications' }" class="btn btn-light text-start border d-flex justify-content-between align-items-center">
                                <span>All Applications</span>
                                <span class="text-muted">></span>
                            </router-link>
                        </div>

                        <div class="card mt-4 border-0 bg-light">
                            <div class="card-body p-3">
                                <div class="fw-bold mb-2">Jobs & Reports</div>
                                <div class="d-grid gap-2 mb-2">
                                    <button class="btn btn-sm btn-outline-primary" type="button" @click="queueJob('/admin/jobs/daily-reminders')">Send Daily Reminders</button>
                                    <button class="btn btn-sm btn-outline-success" type="button" @click="queueJob('/admin/jobs/monthly-report')">Generate Monthly Report</button>
                                </div>
                                <router-link class="btn btn-sm btn-dark w-100" :to="{ name: 'admin_reports' }" target="_blank" rel="noopener">View Reports</router-link>
                                <div v-if="jobMessage" class="small text-muted mt-2">{{ jobMessage }}</div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
        <div class="card shadow-sm border-0 mb-4">
            <div class="card-header bg-white border-bottom py-3 d-flex justify-content-between align-items-center">
                <h5 class="mb-0 fw-bold">Recent System Activity</h5>
            </div>
            <div class="card-body p-0">
                <div class="table-responsive">
                    <table class="table table-hover align-middle mb-0">
                        <thead class="table-light">
                            <tr>
                                <th scope="col" class="ps-4">User / Entity</th>
                                <th scope="col">Role</th>
                                <th scope="col">Status</th>
                                <th scope="col">Last Activity</th>
                                <th scope="col" class="text-end pe-4">Administration</th>
                            </tr>
                        </thead>
                        <tbody v-if="recentActivity.length">
                            <tr v-for="item in recentActivity" :key="`${item.role}-${item.id}`">
                                <td class="ps-4">
                                    <div class="fw-bold">{{ item.title }}</div>
                                    <div class="text-muted small">{{ item.subtitle }}</div>
                                </td>
                                <td><span class="badge bg-secondary">{{ item.role }}</span></td>
                                <td><span class="badge rounded-pill" :class="statusClass(item.status)">{{ item.status }}</span></td>
                                <td>{{ formatDateTime(item.date) }}</td>
                                <td class="text-end pe-4">
                                    <router-link class="btn btn-sm btn-outline-primary" :to="{ name: item.route }">Manage</router-link>
                                </td>
                            </tr>
                        </tbody>
                        <tbody v-else>
                            <tr>
                                <td colspan="5" class="text-center text-muted py-4">No recent activity found.</td>
                            </tr>
                        </tbody>
                    </table>
                </div>
            </div>
        </div>
    </div>
</template>

<script setup>
import { computed, onMounted, ref } from 'vue';
import { api } from '@/auth';

const students = ref([]);
const companies = ref([]);
const drives = ref([]);
const applications = ref([]);
const search = ref('');
const jobMessage = ref('');

const stats = computed(() => {
    return {
        students: students.value.length,
        companies: companies.value.length,
        drives: drives.value.length
    };
});

const pendingApprovals = computed(() => {
    let pendingList = [];

    for (let company of companies.value) {
        if (company.approvalStatus === 'Pending') {
            pendingList.push({
                id: company.id,
                type: 'company',
                label: 'Company Registration',
                title: company.companyName,
                subtitle: company.email || company.hrContact,
                date: null,
                source: company
            });
        }
    }

    for (let drive of drives.value) {
        if (drive.status === 'Pending') {
            pendingList.push({
                id: drive.id,
                type: 'drive',
                label: 'New Placement Drive',
                title: drive.jobTitle,
                subtitle: drive.companyName,
                date: drive.createdAt,
                source: drive
            });
        }
    }

    return pendingList;
});

const recentActivity = computed(() => {
    let activityList = [];

    for (let app of applications.value) {
        activityList.push({
            id: app.id,
            title: app.studentName,
            subtitle: app.jobTitle + ' at ' + app.companyName,
            role: 'Application',
            status: app.status,
            date: app.appliedAt,
            route: 'admin_applications'
        });
    }

    for (let company of companies.value) {
        activityList.push({
            id: company.id,
            title: company.companyName,
            subtitle: company.email,
            role: 'Company',
            status: company.approvalStatus,
            date: null,
            route: 'admin_companies'
        });
    }
    return activityList.slice(0, 10);
});

const searchResults = computed(() => {
    let term = search.value.trim().toLowerCase();
    
    if (term === '') {
        return [];
    }

    let results = [];

    for (let student of students.value) {
        let name = String(student.firstName + ' ' + student.lastName).toLowerCase();
        let email = String(student.email).toLowerCase();
        
        if (name.includes(term) || email.includes(term)) {
            results.push({
                id: student.id,
                role: 'student',
                title: student.firstName + ' ' + student.lastName,
                subtitle: student.email,
                route: 'admin_students'
            });
        }
    }

    for (let company of companies.value) {
        let compName = String(company.companyName).toLowerCase();
        
        if (compName.includes(term)) {
            results.push({
                id: company.id,
                role: 'company',
                title: company.companyName,
                subtitle: company.email,
                route: 'admin_companies'
            });
        }
    }
    return results.slice(0, 10);
});


async function fetchDashboardData() {
    try {
        let studentResponse = await fetch(api + '/admin/students', { credentials: 'include' });
        let studentData = await studentResponse.json();
        students.value = studentData.students || [];

        let companyResponse = await fetch(api + '/admin/companies', { credentials: 'include' });
        let companyData = await companyResponse.json();
        companies.value = companyData.companies || [];

        let driveResponse = await fetch(api + '/admin/drives', { credentials: 'include' });
        let driveData = await driveResponse.json();
        drives.value = driveData.drives || [];

        let appResponse = await fetch(api + '/admin/applications', { credentials: 'include' });
        let appData = await appResponse.json();
        applications.value = appData.applications || [];

    } catch (error) {
        console.error("Failed to load dashboard details");
    }
}

async function setApproval(item, status) {
    let url = '';
    let dataToSend = {};

    if (item.type === 'company') {
        url = api + '/admin/companies';
        item.source.approvalStatus = status;
        dataToSend = item.source;
    } 
    else if (item.type === 'drive') {
        url = api + '/admin/drives';
        item.source.status = status;
        dataToSend = item.source;
    }

    let response = await fetch(url, {
        method: 'PATCH',
        credentials: 'include',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(dataToSend)
    });

    if (response.ok) {
        fetchDashboardData();
    }
}

async function queueJob(path) {
    jobMessage.value = 'Starting job...';
    
    let response = await fetch(api + path, {
        method: 'POST',
        credentials: 'include'
    });
    
    let data = await response.json();
    jobMessage.value = data.message;
}

function formatDateTime(value) {
    if (!value) return 'N/A';
    return String(value).replace('T', ' ').slice(0, 16);
}

function statusClass(status) {
    if (status === 'Approved' || status === 'Selected' || status === 'Active') return 'bg-success';
    if (status === 'Pending' || status === 'Applied') return 'bg-warning text-dark';
    if (status === 'Shortlisted') return 'bg-info text-dark';
    if (status === 'Blacklisted') return 'bg-dark';
    return 'bg-danger';
}

onMounted(() => {
    fetchDashboardData();
});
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

.border-left-success { border-left-color: #198754; }
.border-left-warning { border-left-color: #ffc107; }
.border-left-info { border-left-color: #0dcaf0; }
.search-bar-admin {
    background-color: #f8f9fc;
    border: 1px solid #e3e6f0;
}
</style>