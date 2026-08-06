<template>
    <div class="container my-4 mt-5" id="admin-manage-companies">
        <div class="d-flex flex-column flex-md-row justify-content-between align-items-md-center mb-4">
            <div>
                <h2 class="h3 mb-1 text-gray-800 fw-bold">Manage Companies</h2>
                <nav aria-label="breadcrumb">
                    <ol class="breadcrumb mb-0 small">
                        <li class="breadcrumb-item"><a href="#" class="text-decoration-none">Dashboard</a></li>
                        <li class="breadcrumb-item active">Companies</li>
                    </ol>
                </nav>
            </div>
            <button class="btn btn-primary shadow-sm mt-3 mt-md-0">
                + Onboard Company
            </button>
        </div>
        <div class="card shadow-sm border-0">
            <div
                class="card-header bg-white border-bottom py-3 d-flex justify-content-between align-items-center flex-wrap gap-2">
                <div class="input-group" style="max-width: 300px;">
                    <input type="text" class="form-control form-control-sm bg-light"
                        placeholder="Search company name...">
                    <button class="btn btn-sm btn-outline-secondary">🔍</button>
                </div>
                <select class="form-select form-select-sm" style="width: auto;">
                    <option value="all">All Statuses</option>
                    <option value="pending">Pending</option>
                    <option value="approved">Approved</option>
                </select>
            </div>
            <div class="card-body p-0">
                <div class="table-responsive">
                    <table class="table table-hover align-middle mb-0">
                        <thead class="table-light">
                            <tr>
                                <th class="ps-4">ID</th>
                                <th>Company Info</th>
                                <th>HR Contact</th>
                                <th>Approval Status</th>
                                <th class="text-end pe-4">Actions</th>
                            </tr>
                        </thead>
                        <tbody v-if="loaded && companies.length > 0">
                            <tr v-for="company in companies" :key="company.id">
                                <td class="ps-4 fw-semibold text-muted">{{ company.id }}</td>
                                <td>
                                    <div class="fw-bold text-dark">{{ company.companyName }}</div>
                                    <div class="text-muted small">{{ company.website }}</div>
                                </td>
                                <td>
                                    <div>{{ company.hrName }}</div>
                                    <div class="text-muted small">{{ company.hrContact }}</div>
                                </td>
                                <td><span class="badge bg-success rounded-pill">{{ company.approvalStatus }}</span></td>
                                <td class="text-end pe-4">
                                    <button class="btn btn-outline-info action-btn me-1"
                                        title="View Details">👁️</button>
                                    <button class="btn btn-outline-primary action-btn me-1"
                                        title="Edit Company">✏️</button>
                                    <button class="btn btn-outline-danger action-btn"
                                        title="Delete Company">🗑️</button>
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
            </div>
        </div>
    </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { api } from '@/auth';
const companies = ref([])
const loaded = ref(false)

async function fetchCompanies() {
    const response = await fetch(api + '/admin/companies', {
        method: 'GET',
        credentials: 'include',
    })
    const fetched_data = await response.json()
    if (response.ok) {
        companies.value = fetched_data.companies;
        loaded.value = true;
    }
    console.log(companies.value)
}

onMounted(() => {
    fetchCompanies()
})
</script>