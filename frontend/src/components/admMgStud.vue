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
            <button class="btn btn-primary shadow-sm mt-3 mt-md-0" type="button" v-on:click="takeAction(null, 'add')">
                + Add New Student
            </button>
        </div>
        <div class="card shadow-sm border-0">
            <div
                class="card-header bg-white border-bottom py-3 d-flex justify-content-between align-items-center flex-wrap gap-2">
                <div class="input-group" style="max-width: 300px;">
                    <input type="text" class="form-control form-control-sm bg-light"
                        placeholder="Search by name, email or ID..." v-model="search">
                    <button class="btn btn-sm btn-outline-secondary" type="button" @click="search = ''">🔍</button>
                </div>
                <select class="form-select form-select-sm" style="width: auto;" v-model="branchFilter">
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
                        <tbody v-if="loaded && filteredStudents.length > 0">
                            <tr v-for="student in filteredStudents" :key="student.id">
                                <td class="ps-4 fw-semibold text-muted">{{ student.id }}</td>
                                <td>
                                    <div class="fw-bold text-dark">{{ student.firstName }} {{ student.lastName }}</div>
                                    <div class="text-muted small">{{ student.email }}</div>
                                </td>
                                <td>{{ student.course }}({{ student.branch }}) - {{ student.graduationYear }}</td>
                                <td class="fw-bold text-success">{{ student.cgpa }}</td>
                                <td><span class="badge rounded-pill" :class="student.isActive ? 'bg-success' : 'bg-secondary'">{{ student.isActive ? 'Active' : 'Inactive' }}</span></td>
                                <td class="text-end pe-4">
                                    <button class="btn btn-outline-info action-btn me-1" type="button"
                                        v-on:click="takeAction(student.id, 'view')" title="View Details">👁️</button>
                                    <button class="btn btn-outline-primary action-btn me-1" type="button"
                                        v-on:click="takeAction(student.id, 'edit')" title="Edit Student">✏️</button>
                                    <button class="btn btn-outline-danger action-btn" type="button"
                                        v-on:click="takeAction(student.id, 'delete')"
                                        title="Delete Student">🗑️</button>
                                </td>
                            </tr>
                        </tbody>
                            <tbody v-else>
                                <tr>
                                    <td colspan="6" class="text-center text-muted py-4">
                                        No students found.
                                    </td>
                            </tr>
                        </tbody>
                    </table>
                </div>
            </div>
        </div>
        <div v-if="isOpen"
            class="position-fixed top-0 start-0 w-100 h-100 d-flex justify-content-center align-items-start bg-dark bg-opacity-50 modal-shell"
            style="z-index: 1050;">
            <div class="w-100 px-3 my-4" style="max-width: 760px;">
                <studActions :studentData="student_data" :mode="admin_action" @cancel="closeAction"
                    @save="saveStudent" @confirm-delete="deleteStudent" @add="addStudent"></studActions>
            </div>
        </div>
    </div>
</template>

<script setup>
import { computed, ref, onMounted } from 'vue';
import { api } from '@/auth';
import studActions from './studActions.vue';
const students = ref([])
const loaded = ref(false)
const search = ref('')
const branchFilter = ref('all')

const filteredStudents = computed(() => {
    const term = search.value.trim().toLowerCase()
    return students.value.filter(student => {
        const matchesSearch = !term || [student.firstName, student.lastName, student.email, student.id]
            .some(value => String(value || '').toLowerCase().includes(term))
        const matchesBranch = branchFilter.value === 'all' || String(student.branch || '').toLowerCase() === branchFilter.value
        return matchesSearch && matchesBranch
    })
})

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
const isOpen = ref(false);
const admin_action = ref("");
const student_data = ref({});
async function takeAction(id, action) {
    let student = null;
    if (action === "add"){
        student = null;
    } else {
        student = students.value.find(s => s.id === id);
    } 
    console.log(student)
    student_data.value = student || {};
    admin_action.value = action
    isOpen.value = true
}

function closeAction() {
    isOpen.value = false;
}
async function addStudent(student) {
    const response = await fetch(api + '/admin/students', {
        method: 'POST',
        credentials: 'include',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(student)
    })
    if (response.ok) {
        await fetchStudents()
        closeAction()
    }
    
}
async function saveStudent(student) {
    const response = await fetch(api + '/admin/students', {
        method: 'PATCH',
        credentials: 'include',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(student)
    })
    if (response.ok) {
        await fetchStudents()
        closeAction()
    }
}

async function deleteStudent(id) {
    const response = await fetch(api + '/admin/students', {
        method: 'DELETE',
        credentials: 'include',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ id })
    })
    if (response.ok) {
        await fetchStudents()
        closeAction()
    }
}

onMounted(() => {
    fetchStudents()
})
</script>

<style scoped>
.modal-shell {
    overflow-y: auto;
}
</style>
