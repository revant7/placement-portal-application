<template>
    <div class="container my-4" id="student-dashboard-view">
        <div class="d-flex justify-content-between align-items-center mb-4">
            <div>
                <h2 class="h3 mb-1 text-gray-800 fw-bold">Welcome back, {{ studentName }}</h2>
                <p class="text-muted mb-0">
                    {{ studentSummary }}
                </p>
            </div>
            <button class="btn btn-primary shadow-sm" type="button" @click="scrollToDrives">
                Browse Drives
            </button>
        </div>

        <div v-if="message" class="alert" :class="messageType === 'error' ? 'alert-danger' : 'alert-success'">
            {{ message }}
        </div>
        <div v-if="errorMessage" class="alert alert-danger">
            {{ errorMessage }}
        </div>

        <div class="row g-4 mb-4">
            <div class="col-xl-3 col-md-6">
                <div class="card shadow-sm border-0 dashboard-stat-card py-2">
                    <div class="card-body">
                        <div class="text-xs fw-bold text-primary text-uppercase mb-1">Total Applied</div>
                        <div class="h3 mb-0 fw-bold text-dark">{{ applications.length }}</div>
                    </div>
                </div>
            </div>
            <div class="col-xl-3 col-md-6">
                <div class="card shadow-sm border-0 dashboard-stat-card border-left-warning py-2">
                    <div class="card-body">
                        <div class="text-xs fw-bold text-warning text-uppercase mb-1">Shortlisted</div>
                        <div class="h3 mb-0 fw-bold text-dark">{{ statusCount('Shortlisted') }}</div>
                    </div>
                </div>
            </div>
            <div class="col-xl-3 col-md-6">
                <div class="card shadow-sm border-0 dashboard-stat-card border-left-success py-2">
                    <div class="card-body">
                        <div class="text-xs fw-bold text-success text-uppercase mb-1">Offers Received</div>
                        <div class="h3 mb-0 fw-bold text-dark">{{ selectedCount }}</div>
                    </div>
                </div>
            </div>
            <div class="col-xl-3 col-md-6">
                <div class="card shadow-sm border-0 dashboard-stat-card border-left-info py-2">
                    <div class="card-body">
                        <div class="text-xs fw-bold text-info text-uppercase mb-1">Eligible Drives</div>
                        <div class="h3 mb-0 fw-bold text-dark">{{ eligibleDriveCount }}</div>
                    </div>
                </div>
            </div>
        </div>

        <div v-if="loading" class="text-muted">
            Loading dashboard...
        </div>

        <div v-else class="row g-4">
            <div class="col-lg-8">
                <div class="card shadow-sm border-0 mb-4 h-100">

                    <div v-if="upcomingInterviews.length > 0" class="card shadow-sm border-0 mb-4">
                        <div class="card-header bg-white border-bottom py-3 d-flex align-items-center">
                            <div style="width: 12px; height: 12px; border-radius: 50%;" class="bg-primary me-2"></div>
                            <h5 class="mb-0 fw-bold text-primary">Scheduled Interviews</h5>
                        </div>

                        <div class="card-body">
                            <div class="row g-3">

                                <div class="col-md-6 col-lg-4" v-for="interview in upcomingInterviews"
                                    :key="'int-' + interview.id">
                                    <div class="p-3 border rounded bg-light h-100 border-left-primary">
                                        <h6 class="fw-bold mb-1">{{ interview.jobTitle }}</h6>
                                        <div class="text-muted small mb-3">{{ interview.companyName }}</div>

                                        <div class="mb-2">
                                            <span class="badge bg-primary px-3 py-2">
                                                📅 {{ formatInterviewDate(interview.interviewAt) }}
                                            </span>
                                        </div>

                                        <p v-if="interview.interviewNotes"
                                            class="small mb-0 mt-3 text-secondary border-top pt-2">
                                            <strong>HR Notes:</strong> {{ interview.interviewNotes }}
                                        </p>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </div>

                    <div
                        class="card-header bg-white border-bottom py-3 d-flex justify-content-between align-items-center mt-4">
                        <h5 class="mb-0 fw-bold">My Applications</h5>
                        <span class="badge bg-light text-dark border">{{ applications.length }} total</span>
                    </div>
                    <div class="card shadow-sm border-0 mb-4">
                        <div class="card-body d-flex justify-content-between align-items-center">
                            <div>
                                <h5 class="fw-bold mb-1">Export Data</h5>
                                <p class="text-muted small mb-0">Download a CSV of all your applications.</p>
                            </div>
                            <button class="btn btn-outline-primary" @click="requestExport" :disabled="isExporting">
                                {{ isExporting ? 'Processing...' : 'Export to CSV' }}
                            </button>
                        </div>
                    </div>
                    <div class="card-body p-0" style="max-height: 700px; overflow-y: auto;">
                        <div v-if="applications.length === 0" class="p-4 text-muted">
                            No applications submitted yet.
                        </div>
                        <div v-else class="table-responsive">
                            <table class="table table-hover align-middle mb-0">
                                <thead class="table-light">
                                    <tr>
                                        <th scope="col" class="ps-4">Company & Role</th>
                                        <th scope="col">Applied On</th>
                                        <th scope="col">Status</th>
                                        <th scope="col" class="text-end pe-4">Action</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    <tr v-for="application in applications" :key="application.id">
                                        <td class="ps-4">
                                            <div class="fw-bold">{{ application.companyName }}</div>
                                            <div class="text-muted small">{{ application.jobTitle }}</div>
                                        </td>
                                        <td>{{ formatDate(application.appliedAt) }}</td>
                                        <td>
                                            <span class="badge rounded-pill" :class="statusClass(application.status)">
                                                {{ application.status }}
                                            </span>
                                        </td>
                                        <td class="text-end pe-4">
                                            <button class="btn btn-sm btn-outline-danger" type="button"
                                                @click="withdrawApplication(application.id)">
                                                Withdraw
                                            </button>
                                        </td>
                                    </tr>
                                </tbody>
                            </table>
                        </div>
                    </div>
                </div>
            </div>

            <div class="col-lg-4" id="available-drives">
                <div class="card shadow-sm border-0 mb-4 h-100">
                    <div class="card-header bg-white border-bottom py-3">
                        <div class="d-flex flex-column gap-2">
                            <h5 class="mb-0 fw-bold">Available Drives</h5>
                            <div class="input-group input-group-sm">
                                <input type="text" class="form-control" placeholder="Search title, company, location..."
                                    v-model="searchQuery">
                                <button class="btn btn-outline-secondary" type="button"
                                    @click="searchQuery = ''">Clear</button>
                            </div>
                        </div>
                    </div>
                    <div class="card-body p-0" style="max-height: 700px; overflow-y: auto;">
                        <div v-if="filteredDrives.length === 0" class="p-4 text-muted">
                            No placement drives are available.
                        </div>
                        <div v-else class="list-group list-group-flush">
                            <div v-for="drive in filteredDrives" :key="drive.id" class="list-group-item p-3">
                                <div class="d-flex justify-content-between align-items-start gap-2 mb-1">
                                    <div>
                                        <h6 class="mb-1 fw-bold">{{ drive.jobTitle }}</h6>
                                        <p class="text-muted small mb-0">{{ drive.companyName }}</p>
                                    </div>
                                    <span v-if="drive.alreadyApplied" class="badge bg-info text-dark">Applied</span>
                                    <span v-else-if="drive.isEligible" class="badge bg-success">Eligible</span>
                                    <span v-else class="badge bg-secondary">Not Eligible</span>
                                </div>

                                <p class="small text-secondary mb-2">{{ drive.jobDescription }}</p>
                                <div class="drive-meta small mb-2">
                                    <span>Branch: {{ drive.eligibleBranches || 'All' }}</span>
                                    <span>Batch: {{ drive.eligibleYear }}</span>
                                    <span>Min CGPA: {{ drive.minCgpa ?? 0 }}</span>
                                    <span>{{ drive.jobType }} | {{ drive.locations }}</span>
                                    <span>CTC: {{ drive.ctc }} LPA</span>
                                    <span>Deadline: {{ formatDate(drive.applicationDeadline) }}</span>
                                </div>

                                <div v-if="!drive.isEligible && drive.eligibilityReasons.length"
                                    class="small text-danger mb-2">
                                    {{ drive.eligibilityReasons.join(', ') }}
                                </div>

                                <button class="btn btn-sm w-100"
                                    :class="drive.canApply ? 'btn-primary' : 'btn-outline-secondary'" type="button"
                                    :disabled="!drive.canApply || applyingDriveId === drive.id"
                                    @click="applyToDrive(drive.id)">
                                    {{ applyButtonText(drive) }}
                                </button>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>
</template>

<script setup>
import { computed, onMounted, ref } from 'vue';
import { api } from '@/auth';

const student = ref(null);
const applications = ref([]);
const drives = ref([]);
const loading = ref(true);
const applyingDriveId = ref(null);
const errorMessage = ref('');
const message = ref('');
const messageType = ref('success');
const searchQuery = ref('');
const isExporting = ref(false);

const studentName = computed(() => {
    if (!student.value) {
        return 'Student';
    }
    return `${student.value.firstName || ''} ${student.value.lastName || ''}`.trim() || 'Student';
});

const studentSummary = computed(() => {
    if (!student.value) {
        return 'Here is the status of your campus placement journey.';
    }
    return `${student.value.branch} | Batch ${student.value.graduationYear} | CGPA ${student.value.cgpa}`;
});

const eligibleDriveCount = computed(() => drives.value.filter(drive => drive.isEligible && !drive.alreadyApplied).length);

const filteredDrives = computed(() => {
    const term = searchQuery.value.trim().toLowerCase();
    if (!term) {
        return drives.value;
    }
    return drives.value.filter((drive) => {
        return [drive.jobTitle, drive.companyName, drive.jobDescription, drive.locations, drive.jobType, drive.eligibleBranches]
            .some((value) => String(value || '').toLowerCase().includes(term));
    });
});
function formatInterviewDate(dateString) {
    if (!dateString) return '';
    return String(dateString).replace('T', ' ').slice(0, 16);
}
const upcomingInterviews = computed(() => {
    let interviews = [];
    for (let app of applications.value) {
        if (app.interviewAt) {
            interviews.push(app);
        }
    }
    
    return interviews;
});

async function requestExport() {
    isExporting.value = true;
    try {
        let response = await fetch(api + '/api/student/export-applications', {
            method: 'POST',
            credentials: 'include'
        });
        let data = await response.json();

        alert(data.message);
    } catch (error) {
        alert("Failed to start export.");
    }
    isExporting.value = false;
}

const selectedCount = computed(() => {
    return applications.value.filter(application => ['Selected', 'Offered', 'Offer'].includes(application.status)).length;
});

function statusCount(status) {
    return applications.value.filter(application => application.status === status).length;
}

function statusClass(status) {
    if (status === 'Selected' || status === 'Offered') {
        return 'bg-success';
    }
    if (status === 'Shortlisted') {
        return 'bg-warning text-dark';
    }
    if (status === 'Rejected') {
        return 'bg-danger';
    }
    return 'bg-info text-dark';
}

function formatDate(value) {
    if (!value) {
        return 'Not available';
    }
    const date = new Date(value);
    if (Number.isNaN(date.getTime())) {
        return value;
    }
    return date.toLocaleDateString('en-IN', {
        day: '2-digit',
        month: 'short',
        year: 'numeric'
    });
}

function applyButtonText(drive) {
    if (applyingDriveId.value === drive.id) {
        return 'Applying...';
    }
    if (drive.alreadyApplied) {
        return 'Already Applied';
    }
    if (!drive.isEligible) {
        return 'Not Eligible';
    }
    return 'Apply Now';
}

function showMessage(text, type = 'success') {
    message.value = text;
    messageType.value = type;
}

async function loadDashboard() {
    loading.value = true;
    errorMessage.value = '';
    try {
        const response = await fetch(api + '/student/dashboard', {
            method: 'GET',
            credentials: 'include'
        });
        const fetchedData = await response.json();
        if (!response.ok) {
            throw new Error(fetchedData.message || 'Unable to load student dashboard.');
        }
        student.value = fetchedData.student;
        applications.value = fetchedData.applications || [];
        drives.value = fetchedData.drives || [];
    } catch (error) {
        errorMessage.value = error.message || 'Unable to load student dashboard.';
    } finally {
        loading.value = false;
    }
}

async function applyToDrive(driveId) {
    applyingDriveId.value = driveId;
    showMessage('');
    try {
        const response = await fetch(api + '/student/dashboard', {
            method: 'POST',
            credentials: 'include',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ driveId })
        });
        const result = await response.json();
        if (!response.ok) {
            const reasonText = result.reasons?.length ? ` ${result.reasons.join(', ')}` : '';
            throw new Error((result.message || 'Unable to apply to this drive.') + reasonText);
        }
        showMessage(result.message);
        await loadDashboard();
    } catch (error) {
        showMessage(error.message || 'Unable to apply to this drive.', 'error');
    } finally {
        applyingDriveId.value = null;
    }
}

async function withdrawApplication(applicationId) {
    showMessage('');
    try {
        const response = await fetch(api + '/student/dashboard', {
            method: 'DELETE',
            credentials: 'include',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ applicationId })
        });
        const result = await response.json();
        if (!response.ok) {
            throw new Error(result.message || 'Unable to withdraw application.');
        }
        showMessage(result.message);
        await loadDashboard();
    } catch (error) {
        showMessage(error.message || 'Unable to withdraw application.', 'error');
    }
}

function scrollToDrives() {
    document.getElementById('available-drives')?.scrollIntoView({ behavior: 'smooth' });
}

onMounted(() => {
    loadDashboard();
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

.border-left-success {
    border-left-color: #198754;
}

.border-left-warning {
    border-left-color: #ffc107;
}

.border-left-info {
    border-left-color: #0dcaf0;
}

.drive-meta {
    display: grid;
    gap: 0.25rem;
    color: #495057;
}
</style>
