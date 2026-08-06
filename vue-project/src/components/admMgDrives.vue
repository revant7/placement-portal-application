<template>
    <div class="container my-4 mt-5" id="admin-manage-drives">
        <div class="d-flex flex-column flex-md-row justify-content-between align-items-md-center mb-4">
            <div>
                <h2 class="h3 mb-1 text-gray-800 fw-bold">Manage Placement Drives</h2>
                <nav aria-label="breadcrumb">
                    <ol class="breadcrumb mb-0 small">
                        <li class="breadcrumb-item"><a href="#" class="text-decoration-none">Dashboard</a></li>
                        <li class="breadcrumb-item active">Placement Drives</li>
                    </ol>
                </nav>
            </div>
            <button class="btn btn-primary shadow-sm mt-3 mt-md-0">
                + Create Drive
            </button>
        </div>
        <div class="card shadow-sm border-0">
            <div
                class="card-header bg-white border-bottom py-3 d-flex justify-content-between align-items-center flex-wrap gap-2">
                <div class="input-group" style="max-width: 300px;">
                    <input type="text" class="form-control form-control-sm bg-light"
                        placeholder="Search job title or company...">
                    <button class="btn btn-sm btn-outline-secondary">🔍</button>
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
                        <tbody v-if="loaded && drives.length > 0">
                            <tr v-for="drive in drives" :key="drive.id">
                                <td class="ps-4 fw-semibold text-muted">{{ drive.id }}</td>
                                <td>
                                    <div class="fw-bold text-dark">{{ drive.jobTitle }}</div>
                                    <div class="text-muted small">{{ drive.companyName }}</div>
                                </td>
                                <td>
                                    <div class="small"><span class="fw-semibold">CTC:</span> {{ drive.ctc }}</div>
                                    <div class="small"><span class="fw-semibold">Type:</span> {{ drive.jobType }}</div>
                                </td>
                                <td>{{ drive.applicationDeadline }}</td>
                                <td><span class="badge bg-success rounded-pill">{{ drive.status }}</span></td>
                                <td class="text-end pe-4">
                                    <button class="btn btn-outline-info action-btn me-1"
                                        title="View Details">👁️</button>
                                    <button class="btn btn-outline-primary action-btn me-1"
                                        title="Edit Drive">✏️</button>
                                    <button class="btn btn-outline-danger action-btn" title="Delete Drive">🗑️</button>
                                </td>
                            </tr>
                        </tbody>
                        <tbody v-else>
                            <tr>
                                <td colspan="6" class="text-center text-muted py-4">
                                    No drives found.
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
const drives = ref([])
const loaded = ref(false)

async function fetchDrives() {
    const response = await fetch(api + '/admin/drives', {
        method: 'GET',
        credentials: 'include',
    })
    const fetched_data = await response.json()
    if (response.ok) {
        drives.value = fetched_data.drives;
        loaded.value = true;
    }
    console.log(drives.value)
}

onMounted(() => {
    fetchDrives()
})
</script>