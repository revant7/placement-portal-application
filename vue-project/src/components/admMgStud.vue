<template>
    <div class="container my-4" id="admin-manage-students">
        <div class="d-flex flex-column flex-md-row justify-content-between align-items-md-center mb-4">
            <div>
                <h2 class="h3 mb-1 text-gray-800 fw-bold">Manage Students</h2>
                <nav aria-label="breadcrumb">
                    <ol class="breadcrumb mb-0 small">
                        <li class="breadcrumb-item"><a href="#" class="text-decoration-none">Dashboard</a></li>
                        <li class="breadcrumb-item active">Students</li>
                    </ol>
                </nav>
            </div>
            <button class="btn btn-primary shadow-sm mt-3 mt-md-0">
                + Add New Student
            </button>
        </div>
        <div class="card shadow-sm border-0">
            <div
                class="card-header bg-white border-bottom py-3 d-flex justify-content-between align-items-center flex-wrap gap-2">
                <div class="input-group" style="max-width: 300px;">
                    <input type="text" class="form-control form-control-sm bg-light"
                        placeholder="Search by name, email or ID...">
                    <button class="btn btn-sm btn-outline-secondary">🔍</button>
                </div>
                <select class="form-select form-select-sm" style="width: auto;">
                    <option value="all">All Branches</option>
                    <option value="cse">CSE</option>
                    <option value="it">IT</option>
                    <option value="ece">ECE</option>
                </select>
            </div>
            <div class="card-body p-0">
                <div class="table-responsive">
                    <table class="table table-hover align-middle mb-0">
                        <thead class="table-light">
                            <tr>
                                <th class="ps-4">ID</th>
                                <th>Student Details</th>
                                <th>Branch & Year</th>
                                <th>CGPA</th>
                                <th>Account Status</th>
                                <th class="text-end pe-4">Actions</th>
                            </tr>
                        </thead>
                        <tbody v-if="loaded && students.length > 0">
                            <tr v-for="student in students" :key="student.id">
                                <td class="ps-4 fw-semibold text-muted">{{ student.id }}</td>
                                <td>
                                    <div class="fw-bold text-dark">{{ student.firstName }} {{ student.lastName }}</div>
                                    <div class="text-muted small">{{ student.email }}</div>
                                </td>
                                <td>{{ student.course }}({{ student.branch }}) - {{ student.graduationYear }}</td>
                                <td class="fw-bold text-success">{{ student.cgpa }}</td>
                                <td><span class="badge bg-success rounded-pill">Active</span></td>
                                <td class="text-end pe-4">
                                    <button class="btn btn-outline-info action-btn me-1"
                                        title="View Details">👁️</button>
                                    <button class="btn btn-outline-primary action-btn me-1"
                                        title="Edit Student">✏️</button>
                                    <button class="btn btn-outline-danger action-btn"
                                        title="Delete Student">🗑️</button>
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
const students = ref([])
const loaded = ref(false)

async function fetchStudents() {
    const response = await fetch(api + '/admin/students', {
        method: 'GET',
        credentials: 'include',
    })
    const fetched_data = await response.json()
    if (response.ok) {
        students.value = fetched_data.students;
        loaded.value = true;
    }
    console.log(students.value)
}

onMounted(() => {
    fetchStudents()
})
</script>