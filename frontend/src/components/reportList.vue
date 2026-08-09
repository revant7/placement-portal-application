<template>
    <div class="container my-4">
        <div class="d-flex justify-content-between align-items-center mb-4">
            <div>
                <h2 class="h3 mb-1 text-gray-800 fw-bold">Monthly Placement Reports</h2>
                <p class="text-muted mb-0">View past reports or generate a new one.</p>
            </div>
            <button class="btn btn-success shadow-sm" @click="openModal">
                + Generate New Report
            </button>
        </div>
        <div v-if="jobMessage" class="alert alert-info mb-4">
            {{ jobMessage }}
        </div>
        <div class="card shadow-sm border-0">
            <div class="card-body p-0">
                <table class="table table-hover align-middle mb-0">
                    <thead class="table-light">
                        <tr>
                            <th scope="col" class="ps-4">Report Month</th>
                            <th scope="col">Generated On</th>
                            <th scope="col">Status</th>
                            <th scope="col" class="text-end pe-4">Actions</th>
                        </tr>
                    </thead>
                    <tbody>
                        <tr v-for="report in reports" :key="report.id">
                            <td class="ps-4 fw-bold">{{ report.month }} {{ report.year }}</td>
                            <td>{{ formatDateTime(report.generatedAt) }}</td>
                            <td>
                                <span class="badge bg-success" v-if="report.status === 'Completed'">Ready</span>
                                <span class="badge bg-warning text-dark" v-else>Processing</span>
                            </td>
                            <td class="text-end pe-4">
                                <router-link :to="{ name: 'admin_report_detail', params: { id: report.id } }"
                                    class="btn btn-sm btn-outline-primary" v-if="report.status === 'Completed'">
                                    View Report
                                </router-link>
                            </td>
                        </tr>
                        <tr v-if="reports.length === 0">
                            <td colspan="4" class="text-center text-muted py-4">No reports generated yet.</td>
                        </tr>
                    </tbody>
                </table>
            </div>
        </div>
        <div v-if="showModal" class="simple-modal-overlay">
            <div class="simple-modal-card shadow">
                <h5 class="fw-bold mb-3">Generate Report</h5>

                <div class="mb-3">
                    <label class="form-label">Select Month</label>
                    <select class="form-select" v-model="selectedMonth">
                        <option value="" disabled>Choose a month...</option>
                        <option v-for="month in monthList" :key="month" :value="month">{{ month }}</option>
                    </select>
                </div>

                <div class="mb-4">
                    <label class="form-label">Select Year</label>
                    <select class="form-select" v-model="selectedYear">
                        <option value="" disabled>Choose a year...</option>
                        <option v-for="year in yearList" :key="year" :value="year">{{ year }}</option>
                    </select>
                </div>

                <div class="d-flex justify-content-end gap-2">
                    <button class="btn btn-light border" @click="closeModal">Cancel</button>
                    <button class="btn btn-success shadow-sm" @click="emailReport" :disabled="isSending">
                        {{ isSending ? 'Sending...' : 'Email Report' }}
                    </button>
                    <button class="btn btn-success shadow-sm" @click="generateReport" :disabled="isGenerating">
                        {{ isGenerating ? 'Generating...' : 'Generate Report' }}
                    </button>
                </div>
            </div>
        </div>
    </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { api } from '@/auth';

const reports = ref([]);
const jobMessage = ref('');
const isGenerating = ref(false);
const isSending = ref(false);

const showModal = ref(false);
const selectedMonth = ref('');
const selectedYear = ref('');

const monthList = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
const yearList = [2026, 2027];

async function fetchReports() {
    try {
        let response = await fetch(api + '/admin/jobs/monthly-report', { credentials: 'include' });
        let data = await response.json();

        reports.value = data.reports || [];
    } catch (error) {
        console.error("Failed to fetch reports");
    }
}

function openModal() {
    selectedMonth.value = '';
    selectedYear.value = ''; 
    showModal.value = true;
}

function closeModal() {
    showModal.value = false;
}

async function generateReport() {
    isGenerating.value = true;
    jobMessage.value = 'Asking the server to start the report job...';
    let payload = {
        month: selectedMonth.value,
        year: selectedYear.value
    }

    try {
        let response = await fetch(api + '/admin/jobs/monthly-report', {
            method: 'POST',
            headers: {'Content-Type':'application/json'},
            credentials: 'include',
            body: JSON.stringify(payload)
        });

        let data = await response.json();
        jobMessage.value = data.message;

        await fetchReports();
    } catch (error) {
        jobMessage.value = 'Network error while trying to start the job.';
    }

    isGenerating.value = false;
}

async function emailReport() {
    isSending.value = true
    let payload = {
        month: selectedMonth.value,
        year: selectedYear.value
    }
    const response = await fetch(api + '/admin/jobs/monthly-report/send_mail', {
        method: 'POST',
        credentials: 'include',
        headers: {'Content-Type':'application/json'},
        body: JSON.stringify(payload)
    })
    isSending.value = false
    closeModal()
}

function formatDateTime(value) {
    if (!value) return 'N/A';
    return String(value).replace('T', ' ').slice(0, 16);
}

onMounted(() => {
    fetchReports();
});
</script>

<style scoped>
.simple-modal-overlay {
    position: fixed;
    top: 0;
    left: 0;
    width: 100vw;
    height: 100vh;
    background-color: rgba(0, 0, 0, 0.1); 
    display: flex;
    justify-content: center;
    align-items: center;
    z-index: 1050; 
}

.simple-modal-card {
    background-color: white;
    padding: 24px;
    border-radius: 8px;
    width: 100%;
    max-width: 400px; 
}
</style>