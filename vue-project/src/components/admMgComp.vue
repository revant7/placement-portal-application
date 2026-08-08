<template>
    <div class="container my-4 mt-5" id="admin-manage-companies">
        <div class="d-flex flex-column flex-md-row justify-content-between align-items-md-center mb-4">
            <div>
                <h2 class="h3 mb-1 text-gray-800 fw-bold">Manage Companies</h2>
                <nav aria-label="breadcrumb">
                    <ol class="breadcrumb mb-0 small">
                        <li class="breadcrumb-item"><router-link :to="{ name: 'admin_dashboard' }" class="text-decoration-none">Dashboard</router-link></li>
                        <li class="breadcrumb-item active">Companies</li>
                    </ol>
                </nav>
            </div>
            <button class="btn btn-primary shadow-sm mt-3 mt-md-0" type="button" v-on:click="takeAction(null, 'add')">
                + Add New Company
            </button>
        </div>
        <div class="card shadow-sm border-0">
            <div class="card-header bg-white border-bottom py-3 d-flex justify-content-between align-items-center flex-wrap gap-2">
                <div class="input-group" style="max-width: 300px;">
                    <input type="text" class="form-control form-control-sm bg-light" placeholder="Search company name..." v-model="search">
                    <button class="btn btn-sm btn-outline-secondary">Search</button>
                </div>
                <select class="form-select form-select-sm" style="width: auto;" v-model="statusFilter">
                    <option value="all">All Statuses</option>
                    <option value="Pending">Pending</option>
                    <option value="Approved">Approved</option>
                    <option value="Rejected">Rejected</option>
                    <option value="Blacklisted">Blacklisted</option>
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
                                <th>Account / Approval</th>
                                <th class="text-end pe-4">Actions</th>
                            </tr>
                        </thead>
                        <tbody v-if="loaded && filteredCompanies.length > 0">
                            <tr v-for="company in filteredCompanies" :key="company.id">
                                <td class="ps-4 fw-semibold text-muted">{{ company.id }}</td>
                                <td>
                                    <div class="fw-bold text-dark">{{ company.companyName }}</div>
                                    <div class="text-muted small">{{ company.email || company.website }}</div>
                                </td>
                                <td>
                                    <div>{{ company.hrName }}</div>
                                    <div class="text-muted small">{{ company.hrContact }}</div>
                                </td>
                                <td>
                                    <div><span class="badge rounded-pill" :class="company.isActive ? 'bg-success' : 'bg-secondary'">{{ company.isActive ? 'Active' : 'Inactive' }}</span></div>
                                    <div class="mt-1"><span class="badge rounded-pill" :class="statusClass(company.approvalStatus)">{{ company.approvalStatus }}</span></div>
                                </td>
                                <td class="text-end pe-4">
                                    <button class="btn btn-outline-info action-btn me-1" type="button" @click="takeAction(company.id, 'view')" title="View Details">View</button>
                                    <button class="btn btn-outline-primary action-btn me-1" type="button" @click="takeAction(company.id, 'edit')" title="Edit Company">Edit</button>
                                    <button class="btn btn-outline-danger action-btn" type="button" @click="takeAction(company.id, 'delete')" title="Delete Company">Delete</button>
                                </td>
                            </tr>
                        </tbody>
                        <tbody v-else>
                            <tr>
                                <td colspan="5" class="text-center text-muted py-4">No companies found.</td>
                            </tr>
                        </tbody>
                    </table>
                </div>
            </div>
        </div>
        <div v-if="isOpen" class="position-fixed top-0 start-0 w-100 h-100 d-flex justify-content-center align-items-start bg-dark bg-opacity-50 modal-shell" style="z-index: 1050;">
            <div class="w-100 px-3 my-4" style="max-width: 760px;">
                <compActions :companyData="company_data" :mode="admin_action" @cancel="closeAction" @save="saveCompany" @confirm-delete="deleteCompany" @add="addCompany"></compActions>
            </div>
        </div>
    </div>
</template>

<script setup>
import { computed, ref, onMounted } from 'vue';
import { api } from '@/auth';
import compActions from './compActions.vue';

const companies = ref([])
const loaded = ref(false)
const search = ref('')
const statusFilter = ref('all')
const isOpen = ref(false)
const admin_action = ref('')
const company_data = ref({})

const filteredCompanies = computed(() => {
    const term = search.value.trim().toLowerCase()
    return companies.value.filter(company => {
        const matchesSearch = !term || [company.companyName, company.email, company.hrName, company.hrContact]
            .some(value => String(value || '').toLowerCase().includes(term))
        const matchesStatus = statusFilter.value === 'all' || company.approvalStatus === statusFilter.value
        return matchesSearch && matchesStatus
    })
})

async function fetchCompanies() {
    const response = await fetch(api + '/admin/companies', {
        method: 'GET',
        credentials: 'include',
    })
    const fetched_data = await response.json()
    if (response.ok) {
        companies.value = fetched_data.companies
        loaded.value = true
    }
}

function statusClass(status) {
    if (status === 'Approved') return 'bg-success'
    if (status === 'Pending') return 'bg-warning text-dark'
    if (status === 'Blacklisted') return 'bg-dark'
    return 'bg-danger'
}

function takeAction(id, action) {
    if (action === 'add'){
        company_data.value = {}
    } else {
        company_data.value = companies.value.find(c => c.id === id) || {}
    }
    admin_action.value = action
    isOpen.value = true
}

function closeAction() {
    isOpen.value = false
}
async function addCompany(company) {
    const response = await fetch(api + '/admin/companies', {
        method: 'POST', 
        credentials: 'include', 
        headers: {'Content-Type':'application/json'},
        body: JSON.stringify(company)
    })
    if (response.ok){
        await fetchCompanies()
        closeAction()
    } else {
        console.log(await response.json())
    }
    
}

async function saveCompany(company) {
    const response = await fetch(api + '/admin/companies', {
        method: 'PATCH',
        credentials: 'include',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(company)
    })
    if (response.ok) {
        await fetchCompanies()
        closeAction()
    }
}

async function deleteCompany(id) {
    const response = await fetch(api + '/admin/companies', {
        method: 'DELETE',
        credentials: 'include',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ id })
    })
    if (response.ok) {
        await fetchCompanies()
        closeAction()
    }
}

onMounted(fetchCompanies)
</script>

<style scoped>
.modal-shell { overflow-y: auto; }
</style>
