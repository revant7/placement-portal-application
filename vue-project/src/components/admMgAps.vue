<template>
    <div class="container my-4 mt-5" id="admin-manage-applications">
        <div class="d-flex flex-column flex-md-row justify-content-between align-items-md-center mb-4">
            <div>
                <h2 class="h3 mb-1 text-gray-800 fw-bold">Manage Applications</h2>
                <nav aria-label="breadcrumb">
                    <ol class="breadcrumb mb-0 small">
                        <li class="breadcrumb-item"><router-link :to="{ name: 'admin_dashboard' }" class="text-decoration-none">Dashboard</router-link></li>
                        <li class="breadcrumb-item active">Applications</li>
                    </ol>
                </nav>
            </div>
            <button class="btn btn-primary shadow-sm mt-3 mt-md-0" type="button" v-on:click="takeAction(null, 'add')">
                + Add New Application
            </button>
        </div>

        <div class="card shadow-sm border-0">
            <div class="card-header bg-white border-bottom py-3 d-flex justify-content-between align-items-center flex-wrap gap-2">
                <div class="input-group" style="max-width: 320px;">
                    <input type="text" class="form-control form-control-sm bg-light" placeholder="Search app, student, company..." v-model="search">
                    <button class="btn btn-sm btn-outline-secondary">Search</button>
                </div>
                <select class="form-select form-select-sm" style="width: auto;" v-model="statusFilter">
                    <option value="all">All Application Statuses</option>
                    <option value="Applied">Applied</option>
                    <option value="Shortlisted">Shortlisted</option>
                    <option value="Selected">Selected</option>
                    <option value="Rejected">Rejected</option>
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
                        <tbody v-if="loaded && filteredApplications.length > 0">
                            <tr v-for="application in filteredApplications" :key="application.id">
                                <td class="ps-4 fw-semibold text-muted">{{ application.id }}</td>
                                <td>
                                    <div class="fw-bold text-dark">{{ application.studentName }}</div>
                                    <div class="text-muted small">ID: {{ application.studentId }}</div>
                                </td>
                                <td>
                                    <div class="fw-bold">{{ application.jobTitle }}</div>
                                    <div class="text-muted small">{{ application.companyName }}</div>
                                </td>
                                <td>{{ formatDateTime(application.appliedAt) }}</td>
                                <td><span class="badge rounded-pill" :class="statusClass(application.status)">{{ application.status }}</span></td>
                                <td class="text-end pe-4">
                                    <button class="btn btn-outline-info action-btn me-1" type="button" @click="takeAction(application.id, 'view')">View</button>
                                    <button class="btn btn-outline-primary action-btn me-1" type="button" @click="takeAction(application.id, 'edit')">Edit</button>
                                    <button class="btn btn-outline-danger action-btn" type="button" @click="takeAction(application.id, 'delete')">Delete</button>
                                </td>
                            </tr>
                        </tbody>
                        <tbody v-else>
                            <tr>
                                <td colspan="6" class="text-center text-muted py-4">No applications found.</td>
                            </tr>
                        </tbody>
                    </table>
                </div>
            </div>
        </div>
        <div v-if="isOpen" class="position-fixed top-0 start-0 w-100 h-100 d-flex justify-content-center align-items-start bg-dark bg-opacity-50 modal-shell" style="z-index: 1050;">
            <div class="w-100 px-3 my-4" style="max-width: 680px;">
                <appActions :applicationData="application_data" :mode="admin_action" @cancel="closeAction" @save="saveApplication" @confirm-delete="deleteApplication" @add="addApplication"></appActions>
            </div>
        </div>
    </div>
</template>

<script setup>
import { computed, ref, onMounted } from 'vue';
import { api } from '@/auth';
import appActions from './appActions.vue';

const applications = ref([])
const loaded = ref(false)
const search = ref('')
const statusFilter = ref('all')
const isOpen = ref(false)
const admin_action = ref('')
const application_data = ref({})

const filteredApplications = computed(() => {
    const term = search.value.trim().toLowerCase()
    return applications.value.filter(application => {
        const matchesSearch = !term || [application.id, application.studentName, application.studentId, application.companyName, application.jobTitle]
            .some(value => String(value || '').toLowerCase().includes(term))
        const matchesStatus = statusFilter.value === 'all' || application.status === statusFilter.value
        return matchesSearch && matchesStatus
    })
})

async function fetchApplications() {
    const response = await fetch(api + '/admin/applications', {
        method: 'GET',
        credentials: 'include',
    })
    const fetched_data = await response.json()
    if (response.ok) {
        applications.value = fetched_data.applications
        loaded.value = true
    }
}

function formatDateTime(value) {
    if (!value) return 'N/A'
    return String(value).replace('T', ' ').slice(0, 16)
}

function statusClass(status) {
    if (status === 'Selected') return 'bg-success'
    if (status === 'Rejected') return 'bg-danger'
    if (status === 'Shortlisted') return 'bg-info text-dark'
    return 'bg-warning text-dark'
}

function takeAction(id, action) {
    if (action === 'add'){
        application_data.value = {}
    } else {
        application_data.value = applications.value.find(a => a.id === id) || {}
    }
    admin_action.value = action
    isOpen.value = true
}

function closeAction() {
    isOpen.value = false
}
async function addApplication(application) {
    const response = await fetch(api + '/admin/applications', {
        method: 'POST', 
        headers: {
            'Content-Type':'application/json'
        },
        credentials: 'include',
        body: JSON.stringify(application)
    })
    if (response.ok){
        await fetchApplications()
        closeAction()
    }
    
}

async function saveApplication(application) {
    const response = await fetch(api + '/admin/applications', {
        method: 'PATCH',
        credentials: 'include',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(application)
    })
    if (response.ok) {
        await fetchApplications()
        closeAction()
    }
}

async function deleteApplication(id) {
    const response = await fetch(api + '/admin/applications', {
        method: 'DELETE',
        credentials: 'include',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ id })
    })
    if (response.ok) {
        await fetchApplications()
        closeAction()
    }
}

onMounted(fetchApplications)
</script>

<style scoped>
.modal-shell { overflow-y: auto; }
</style>
