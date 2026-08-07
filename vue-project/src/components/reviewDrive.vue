<template>
    <div class="container my-4" id="review-applicants-view">
        <div class="d-flex justify-content-between align-items-center mb-4">
            <div>
                <h2 class="h3 mb-1 text-gray-800 fw-bold">Manage Applicants</h2>
                <nav aria-label="breadcrumb">
                    <ol class="breadcrumb mb-0">
                        <li class="breadcrumb-item">
                            <router-link :to="{ name: 'company_dashboard' }"
                                class="text-decoration-none">Dashboard</router-link>
                        </li>
                        <li class="breadcrumb-item active" aria-current="page">{{ drive.title || 'Drive' }}</li>
                    </ol>
                </nav>
            </div>
            <router-link :to="{ name: 'company_dashboard' }">
                <button class="btn btn-outline-secondary shadow-sm">
                    Back
                </button>
            </router-link>
        </div>

        <div v-if="message" class="alert" :class="messageType === 'error' ? 'alert-danger' : 'alert-success'">
            {{ message }}
        </div>
        <div v-if="errorMessage" class="alert alert-danger">
            {{ errorMessage }}
        </div>

        <div v-if="loaded && drive.id" class="card shadow-sm border-0 mb-4 drive-summary-card">
            <div class="card-body p-4">
                <div class="row align-items-center">
                    <div class="col-md-8">
                        <h4 class="fw-bold mb-2">{{ drive.title }}</h4>
                        <div class="d-flex flex-wrap gap-3 text-muted small mb-2">
                            <span><span class="fw-semibold text-dark">ID:</span> {{ drive.id }}</span>
                            <span class="opacity-25">|</span>
                            <span><span class="fw-semibold text-dark">Type:</span> {{ drive.job_type }}</span>
                            <span class="opacity-25">|</span>
                            <span><span class="fw-semibold text-dark">CTC:</span> {{ drive.ctc }} LPA</span>
                            <span class="opacity-25">|</span>
                            <span><span class="fw-semibold text-dark">Location:</span> {{ drive.locations }}</span>
                        </div>
                        <div class="d-flex flex-wrap gap-3 text-muted small mb-0">
                            <span><span class="fw-semibold text-dark">Branches:</span> {{ drive.eligible_branches
                                }}</span>
                            <span class="opacity-25">|</span>
                            <span><span class="fw-semibold text-dark">Min CGPA:</span> {{ drive.min_cgpa }}</span>
                            <span class="opacity-25">|</span>
                            <span><span class="fw-semibold text-dark">Deadline:</span> {{
                                formatDate(drive.application_deadline) }}</span>
                        </div>
                    </div>
                    <div class="col-md-4 text-md-end mt-3 mt-md-0">
                        <div class="d-inline-block text-center me-3">
                            <h4 class="fw-bold text-primary mb-0">{{ applications.length }}</h4>
                            <small class="text-muted">Total Applied</small>
                        </div>
                        <div class="d-inline-block text-center">
                            <h4 class="fw-bold text-warning mb-0">{{ shortlistedCount }}</h4>
                            <small class="text-muted">Shortlisted</small>
                        </div>
                    </div>
                </div>
            </div>
        </div>

        <div v-if="loaded" class="card shadow-sm border-0">
            <div class="card-header bg-white border-bottom py-3 d-flex justify-content-between align-items-center">
                <h5 class="mb-0 fw-bold">Student Applications</h5>
                <div class="d-flex gap-2">
                    <input type="text" class="form-control form-control-sm" placeholder="Search name..."
                        style="width: 200px;" v-model="searchText">
                    <select class="form-select form-select-sm" style="width: 150px;" v-model="statusFilter">
                        <option value="all">All Statuses</option>
                        <option value="Applied">Applied</option>
                        <option value="Shortlisted">Shortlisted</option>
                        <option value="Selected">Selected</option>
                        <option value="Rejected">Rejected</option>
                    </select>
                    <button class="btn btn-sm btn-outline-dark" type="button" v-on:click="exportApplications">Export
                        CSV</button>
                </div>
            </div>

            <div v-if="selectedApplication" class="border-bottom bg-light p-3">
                <div class="d-flex flex-column flex-md-row justify-content-between align-items-md-center gap-3">
                    <div>
                        <div class="fw-bold">Schedule Interview</div>
                        <div class="text-muted small">{{ selectedApplication.student.firstName }} {{ selectedApplication.student.lastName }} - {{ selectedApplication.student.email }}</div>
                    </div>
                    <div class="d-flex flex-column flex-md-row gap-2 flex-grow-1">
                        <input type="datetime-local" class="form-control form-control-sm" v-model="interviewForm.interviewAt">
                        <input type="text" class="form-control form-control-sm" placeholder="Interview notes" v-model="interviewForm.interviewNotes">
                        <button class="btn btn-sm btn-primary" type="button" @click="saveInterviewSchedule">Save</button>
                        <button class="btn btn-sm btn-outline-secondary" type="button" @click="clearScheduleForm">Cancel</button>
                    </div>
                </div>
            </div>

            <div class="card-body p-0">
                <div v-if="filteredApplications.length === 0" class="p-4 text-muted">
                    No applications found for this drive.
                </div>
                <div v-else class="table-responsive">
                    <table class="table table-hover align-middle mb-0">
                        <thead class="table-light">
                            <tr>
                                <th scope="col" class="ps-4">Candidate Name</th>
                                <th scope="col">Branch & Batch</th>
                                <th scope="col">CGPA</th>
                                <th scope="col">Applied On</th>
                                <th scope="col">Profile</th>
                                <th scope="col">Current Status</th>
                                <th scope="col" class="text-end pe-4">Update Status</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr v-for="application in filteredApplications" :key="application.id">
                                <td class="ps-4">
                                    <div class="d-flex align-items-center">
                                        <div class="applicant-avatar me-3">{{ initials(application.student) }}</div>
                                        <div>
                                            <div class="fw-bold">{{ application.student.firstName }} {{
                                                application.student.lastName }}</div>
                                            <div class="text-muted small">{{ application.student.email }}</div>
                                        </div>
                                    </div>
                                </td>
                                <td>{{ application.student.branch }} - {{ application.student.year }}</td>
                                <td class="fw-medium text-dark">{{ application.student.cgpa }}</td>
                                <td>{{ formatDate(application.appliedAt) }}</td>
                                <td>
                                    <button class="btn btn-sm btn-light border text-primary" type="button"
                                        v-on:click="viewProfile(application)">
                                        View Profile
                                    </button>
                                </td>
                                <td>
                                    <span class="badge rounded-pill" :class="statusClass(application.status)">
                                        {{ application.status }}
                                    </span>
                                    <div v-if="application.student.interviewAt" class="text-muted small mt-1">
                                        Interview: {{ formatDate(application.student.interviewAt) }}
                                    </div>
                                </td>
                                <td class="text-end pe-4">
                                    <div class="btn-group btn-group-sm">
                                        <button class="btn btn-outline-success" type="button"
                                            :disabled="application.status === 'Shortlisted'"
                                            v-on:click="updateStatus(application.id, 'Shortlisted')">Shortlist</button>
                                        <button class="btn btn-outline-primary" type="button"
                                            :disabled="application.status === 'Selected'"
                                            v-on:click="updateStatus(application.id, 'Selected')">Select</button>
                                        <button class="btn btn-outline-danger" type="button"
                                            :disabled="application.status === 'Rejected'"
                                            v-on:click="updateStatus(application.id, 'Rejected')">Reject</button>
                                        <button class="btn btn-outline-dark" type="button"
                                            v-on:click="openScheduleForm(application)">Schedule</button>
                                    </div>
                                </td>
                            </tr>
                        </tbody>
                    </table>
                </div>
                <div class="d-flex justify-content-between align-items-center p-3 border-top bg-light">
                    <span class="small text-muted">Showing {{ filteredApplications.length }} of {{ applications.length
                        }} entries</span>
                </div>
            </div>
            <div v-if="isViewProfile"
                class="position-fixed top-0 start-0 w-100 h-100 d-flex justify-content-center align-items-start modal-shell"
                style="z-index: 1050;">
                <div class="w-100 px-3 my-4" style="max-width: 760px;">
                    <studActions :studentData="studentProfileData" :mode="'view'" @cancel="closeAction"></studActions>
                </div>
            </div>
        </div>

        <div v-else class="text-muted">
            Loading drive details...
        </div>
    </div>
</template>

<script setup>
import { computed, onMounted, ref } from 'vue';
import { useRoute } from 'vue-router';
import { api } from '@/auth';
import studActions from './studActions.vue';

const props = defineProps({
    id: {
        type: [String, Number],
        default: ""
    }
})

const route = useRoute()
const drive = ref({})
const applications = ref([])
const loaded = ref(false)
const searchText = ref("")
const statusFilter = ref("all")
const message = ref("")
const messageType = ref("success")
const errorMessage = ref("")
const selectedApplication = ref(null)
const interviewForm = ref({ interviewAt: "", interviewNotes: "" })

const filteredApplications = computed(() => {
    return applications.value.filter((application) => {
        const fullName = `${application.student.firstName} ${application.student.lastName}`.toLowerCase()
        const email = application.student.email.toLowerCase()
        const search = searchText.value.toLowerCase()
        const matchesSearch = !search || fullName.includes(search) || email.includes(search)
        const matchesStatus = statusFilter.value === "all" || application.status === statusFilter.value
        return matchesSearch && matchesStatus
    })
})

const shortlistedCount = computed(() => {
    return applications.value.filter((application) => application.status === "Shortlisted").length
})

const driveId = computed(() => {
    return props.id || route.params.id
})

async function getResponseData(response) {
    const text = await response.text()
    try {
        return JSON.parse(text)
    } catch (error) {
        return {
            message: text || "Server returned an invalid response."
        }
    }
}

async function loadDriveDetails() {
    if (!driveId.value) {
        errorMessage.value = "Drive id is missing."
        loaded.value = true
        return
    }
    const response = await fetch(api + '/company/review-drive/' + driveId.value, {
        method: 'GET',
        credentials: 'include',
    })
    const fetched_data = await getResponseData(response)
    if (response.ok) {
        drive.value = fetched_data.drive
        applications.value = fetched_data.drive.applications
    } else {
        errorMessage.value = fetched_data.message
    }
    loaded.value = true
}

async function updateStatus(applicationId, status) {
    const response = await fetch(api + '/company/review-drive/' + driveId.value, {
        method: 'POST',
        credentials: 'include',
        headers: {
            "Content-Type": "application/json",
        },
        body: JSON.stringify({
            applicationId: applicationId,
            status: status
        })
    })
    const fetched_data = await getResponseData(response)
    if (response.ok) {
        message.value = fetched_data.message
        messageType.value = "success"
        loadDriveDetails()
    } else {
        message.value = fetched_data.message
        messageType.value = "error"
    }
}
const isViewProfile = ref(false);
const studentProfileData = ref({});

function openScheduleForm(application) {
    selectedApplication.value = application
    interviewForm.value = {
        interviewAt: application.student.interviewAt ? application.student.interviewAt.slice(0, 16) : "",
        interviewNotes: application.student.interviewNotes || ""
    }
}

function clearScheduleForm() {
    selectedApplication.value = null
    interviewForm.value = { interviewAt: "", interviewNotes: "" }
}

async function saveInterviewSchedule() {
    if (!selectedApplication.value) {
        return
    }
    const response = await fetch(api + '/company/review-drive/' + driveId.value, {
        method: 'PATCH',
        credentials: 'include',
        headers: {
            "Content-Type": "application/json",
        },
        body: JSON.stringify({
            action: 'schedule-interview',
            applicationId: selectedApplication.value.id,
            interviewAt: interviewForm.value.interviewAt,
            interviewNotes: interviewForm.value.interviewNotes,
        })
    })
    const fetched_data = await getResponseData(response)
    if (response.ok) {
        message.value = fetched_data.message
        messageType.value = "success"
        clearScheduleForm()
        loadDriveDetails()
    } else {
        message.value = fetched_data.message
        messageType.value = "error"
    }
}

function viewProfile(application) {
    if (application && application.student && application.student.id) {
        studentProfileData.value = application.student;
        isViewProfile.value = true;
    }
}
function closeAction() {
    isViewProfile.value = false;
    studentProfileData.value = {};
}

function exportApplications() {
    const rows = [["Name", "Email", "Branch", "Batch", "CGPA", "Status", "Applied On"]]
    filteredApplications.value.forEach((application) => {
        rows.push([
            `${application.student.firstName} ${application.student.lastName}`,
            application.student.email,
            application.student.branch,
            application.student.year,
            application.student.cgpa,
            application.status,
            formatDate(application.appliedAt)
        ])
    })
    const csv = rows.map((row) => row.map((value) => `"${String(value).replaceAll('"', '""')}"`).join(",")).join("\n")
    const blob = new Blob([csv], { type: "text/csv" })
    const url = URL.createObjectURL(blob)
    const link = document.createElement("a")
    link.href = url
    link.download = "drive_applications.csv"
    link.click()
    URL.revokeObjectURL(url)
}

function initials(student) {
    const firstInitial = student.firstName ? student.firstName.charAt(0) : ""
    const lastInitial = student.lastName ? student.lastName.charAt(0) : ""
    return (firstInitial + lastInitial).toUpperCase() || "ST"
}

function formatDate(value) {
    if (!value) {
        return "Not Available"
    }
    const date = new Date(value)
    if (Number.isNaN(date.getTime())) {
        return value
    }
    return date.toLocaleDateString("en-IN", {
        day: "2-digit",
        month: "short",
        year: "numeric"
    })
}

function statusClass(status) {
    if (status === "Shortlisted") {
        return "bg-warning text-dark"
    }
    if (status === "Selected") {
        return "bg-success"
    }
    if (status === "Rejected") {
        return "bg-danger"
    }
    return "bg-secondary"
}

onMounted(() => {
    loadDriveDetails()
})
</script>

<style scoped>
.form-control:focus,
.form-select:focus {
    border-color: #0d6efd;
    box-shadow: 0 0 0 0.25rem rgba(13, 110, 253, 0.15);
}

.applicant-avatar {
    width: 40px;
    height: 40px;
    background-color: #e3f2fd;
    color: #0d6efd;
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: bold;
    border-radius: 50%;
}

.drive-summary-card {
    background: linear-gradient(135deg, #f8f9fc 0%, #eef2f7 100%);
    border-left: 4px solid #0d6efd;
}
</style>
