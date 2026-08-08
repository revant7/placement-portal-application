<template>
    <div class="container my-4 mt-5" id="admin-manage-drives">
        <div class="d-flex flex-column flex-md-row justify-content-between align-items-md-center mb-4">
            <div>
                <h2 class="h3 mb-1 text-gray-800 fw-bold">Manage Placement Drives</h2>
                <nav aria-label="breadcrumb">
                    <ol class="breadcrumb mb-0 small">
                        <li class="breadcrumb-item"><router-link :to="{ name: 'admin_dashboard' }" class="text-decoration-none">Dashboard</router-link></li>
                        <li class="breadcrumb-item active">Placement Drives</li>
                    </ol>
                </nav>
            </div>
            <button class="btn btn-primary shadow-sm mt-3 mt-md-0" type="button" v-on:click="takeAction(null, 'add')">
                + Add New Drive
            </button>
        </div>
        <div class="card shadow-sm border-0">
            <div class="card-header bg-white border-bottom py-3 d-flex justify-content-between align-items-center flex-wrap gap-2">
                <div class="input-group" style="max-width: 320px;">
                    <input type="text" class="form-control form-control-sm bg-light" placeholder="Search job title or company..." v-model="search">
                    <button class="btn btn-sm btn-outline-secondary">Search</button>
                </div>
            </div>
            <div class="card-body p-0">
                <div class="table-responsive">
                    <table class="table table-hover align-middle mb-0">
                        <thead class="table-light">
                            <tr>
                                <th class="ps-4">Drive ID</th>
                                <th>Role & Company</th>
                                <th>Job Details</th>
                                <th>Deadline</th>
                                <th>Status</th>
                                <th class="text-end pe-4">Actions</th>
                            </tr>
                        </thead>
                        <tbody v-if="loaded && filteredDrives.length > 0">
                            <tr v-for="drive in filteredDrives" :key="drive.id">
                                <td class="ps-4 fw-semibold text-muted">{{ drive.id }}</td>
                                <td>
                                    <div class="fw-bold text-dark">{{ drive.jobTitle }}</div>
                                    <div class="text-muted small">{{ drive.companyName }}</div>
                                </td>
                                <td>
                                    <div class="small"><span class="fw-semibold">CTC:</span> {{ drive.ctc }} LPA</div>
                                    <div class="small"><span class="fw-semibold">Type:</span> {{ drive.jobType }}</div>
                                    <div class="small"><span class="fw-semibold">Min CGPA:</span> {{ drive.minCgpa }}</div>
                                </td>
                                <td>{{ formatDateTime(drive.applicationDeadline) }}</td>
                                <td><span class="badge rounded-pill" :class="statusClass(drive.status)">{{ drive.status }}</span></td>
                                <td class="text-end pe-4">
                                    <button class="btn btn-outline-info action-btn me-1" type="button" @click="takeAction(drive.id, 'view')">View</button>
                                    <button class="btn btn-outline-primary action-btn me-1" type="button" @click="takeAction(drive.id, 'edit')">Edit</button>
                                    <button class="btn btn-outline-danger action-btn" type="button" @click="takeAction(drive.id, 'delete')">Delete</button>
                                </td>
                            </tr>
                        </tbody>
                        <tbody v-else>
                            <tr>
                                <td colspan="6" class="text-center text-muted py-4">No drives found.</td>
                            </tr>
                        </tbody>
                    </table>
                </div>
            </div>
        </div>
        <div v-if="isOpen" class="position-fixed top-0 start-0 w-100 h-100 d-flex justify-content-center align-items-start bg-dark bg-opacity-50 modal-shell" style="z-index: 1050;">
            <div class="w-100 px-3 my-4" style="max-width: 820px;">
                <driveActions :driveData="drive_data" :mode="admin_action" @cancel="closeAction" @save="saveDrive" @confirm-delete="deleteDrive" @add="addDrive"></driveActions>
            </div>
        </div>
    </div>
</template>

<script setup>
import { computed, ref, onMounted } from 'vue';
import { api } from '@/auth';
import driveActions from './driveActions.vue';

const drives = ref([])
const loaded = ref(false)
const search = ref('')
const isOpen = ref(false)
const admin_action = ref('')
const drive_data = ref({})

const filteredDrives = computed(() => {
    const term = search.value.trim().toLowerCase()
    if (!term) return drives.value
    return drives.value.filter(drive => [drive.jobTitle, drive.companyName, drive.jobType, drive.locations, drive.status]
        .some(value => String(value || '').toLowerCase().includes(term)))
})

async function fetchDrives() {
    const response = await fetch(api + '/admin/drives', {
        method: 'GET',
        credentials: 'include',
    })
    const fetched_data = await response.json()
    if (response.ok) {
        drives.value = fetched_data.drives
        loaded.value = true
    }
}

function formatDateTime(value) {
    if (!value) return 'N/A'
    return String(value).replace('T', ' ').slice(0, 16)
}

function statusClass(status) {
    if (status === 'Approved') return 'bg-success'
    if (status === 'Pending') return 'bg-warning text-dark'
    if (status === 'Closed') return 'bg-secondary'
    return 'bg-danger'
}

function takeAction(id, action) {
    let student = null;
    if (action === "add"){
        drive_data.value = {}
    } else {
        drive_data.value = drives.value.find(d => d.id === id) || {}
    }
    admin_action.value = action
    isOpen.value = true
}

function closeAction() {
    isOpen.value = false
}
async function addDrive(drive) {
    const response = await fetch(api + '/admin/drives', {
        method: 'POST',
        credentials: 'include',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(drive)
    })
    if (response.ok) {
        await fetchDrives()
        closeAction()
    }
    
}
async function saveDrive(drive) {
    const response = await fetch(api + '/admin/drives', {
        method: 'PATCH',
        credentials: 'include',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(drive)
    })
    if (response.ok) {
        await fetchDrives()
        closeAction()
    }
}

async function deleteDrive(id) {
    const response = await fetch(api + '/admin/drives', {
        method: 'DELETE',
        credentials: 'include',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ id })
    })
    if (response.ok) {
        await fetchDrives()
        closeAction()
    }
}

onMounted(fetchDrives)
</script>

<style scoped>
.modal-shell { overflow-y: auto; }
</style>
