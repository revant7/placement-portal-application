<template>
    <div class="container my-4 mt-5" id="admin-manage-applications">
        <div class="d-flex flex-column flex-md-row justify-content-between align-items-md-center mb-4">
            <div>
                <h2 class="h3 mb-1 text-gray-800 fw-bold">Manage Applications</h2>
                <nav aria-label="breadcrumb">
                    <ol class="breadcrumb mb-0 small">
                        <li class="breadcrumb-item"><a href="#" class="text-decoration-none">Dashboard</a></li>
                        <li class="breadcrumb-item active">Applications</li>
                    </ol>
                </nav>
            </div>
            <button class="btn btn-primary shadow-sm mt-3 mt-md-0">
                + Log Application Manually
            </button>
        </div>

        <div class="card shadow-sm border-0">
            <div
                class="card-header bg-white border-bottom py-3 d-flex justify-content-between align-items-center flex-wrap gap-2">
                <div class="input-group" style="max-width: 300px;">
                    <input type="text" class="form-control form-control-sm bg-light"
                        placeholder="Search App ID or Student...">
                    <button class="btn btn-sm btn-outline-secondary">🔍</button>
                </div>
                <select class="form-select form-select-sm" style="width: auto;">
                    <option value="all">All Application Statuses</option>
                    <option value="applied">Applied</option>
                    <option value="shortlisted">Shortlisted</option>
                    <option value="selected">Selected</option>
                    <option value="rejected">Rejected</option>
                </select>
            </div>
            <div class="card-body p-0">
                <div class="table-responsive">
                    <table class="table table-hover align-middle mb-0">
                        <thead class="table-light">
                            <tr>
                                <th class="ps-4">App ID</th>
                                <th>Student</th>
                                <th>Drive & Company</th>
                                <th>Date Applied</th>
                                <th>Status</th>
                                <th class="text-end pe-4">Actions</th>
                            </tr>
                        </thead>
                        <tbody v-if="loaded && applications.length > 0">
                            <tr v-for="application in applications" :key="application.id">
                                <td class="ps-4 fw-semibold text-muted">{{ application.id }}</td>
                                <td>
                                    <div class="fw-bold text-dark">{{ application.studentName }}</div>
                                    <div class="text-muted small">ID: {{ application.studentId }}</div>
                                </td>
                                <td>
                                    <div class="fw-bold">{{ application.jobTitle }}</div>
                                    <div class="text-muted small">{{ application.companyName }}</div>
                                </td>
                                <td>{{ application.appliedAt }}</td>
                                <td><span class="badge bg-warning text-dark rounded-pill">{{ application.status
                                }}</span></td>
                                <td class="text-end pe-4">
                                    <button class="btn btn-outline-info action-btn me-1"
                                        title="View Application">👁️</button>
                                    <button class="btn btn-outline-primary action-btn me-1"
                                        title="Edit Application">✏️</button>
                                    <button class="btn btn-outline-danger action-btn"
                                        title="Delete Application">🗑️</button>
                                </td>
                            </tr>
                        </tbody>
                        <tbody v-else>
                            <tr>
                                <td colspan="6" class="text-center text-muted py-4">
                                    No applications found.
                                </td>
                            </tr>
                        </tbody>
                    </table>
                </div>
                <div class="card-footer bg-white border-0 py-3 d-flex justify-content-end">
                    <nav>
                        <ul class="pagination pagination-sm mb-0">
                            <li class="page-item disabled"><a class="page-link" href="#">Previous</a></li>
                            <li class="page-item active"><a class="page-link" href="#">1</a></li>
                            <li class="page-item"><a class="page-link" href="#">2</a></li>
                            <li class="page-item"><a class="page-link" href="#">Next</a></li>
                        </ul>
                    </nav>
                </div>
            </div>
        </div>
    </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { api } from '@/auth';
const applications = ref([])
const loaded = ref(false)

async function fetchApplications() {
    const response = await fetch(api + '/admin/applications', {
        method: 'GET',
        credentials: 'include',
    })
    const fetched_data = await response.json()
    if (response.ok) {
        applications.value = fetched_data.applications;
        loaded.value = true;
    }
    console.log(applications.value)
}

onMounted(() => {
    fetchApplications()
})
</script>