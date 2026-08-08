<template>
    <div class="container my-4">
        <div class="d-flex justify-content-between align-items-center mb-4">
            <div>
                <h2 class="h3 mb-1 text-gray-800 fw-bold">Monthly Placement Reports</h2>
                <p class="text-muted mb-0">View past reports or generate a new one.</p>
            </div>
            <button class="btn btn-success shadow-sm" @click="generateReport" :disabled="isGenerating">
                {{ isGenerating ? 'Generating...' : '+ Generate New Report' }}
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
                            <td>{{ formatDateTime(report.createdAt) }}</td>
                            <td>
                                <span class="badge bg-success" v-if="report.status === 'Completed'">Ready</span>
                                <span class="badge bg-warning text-dark" v-else>Processing</span>
                            </td>
                            <td class="text-end pe-4">
                                <router-link 
                                    :to="{ name: 'admin_report_detail', params: { id: report.id } }" 
                                    class="btn btn-sm btn-outline-primary"
                                    v-if="report.status === 'Completed'">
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
    </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { api } from '@/auth';

const reports = ref([]);
const jobMessage = ref('');
const isGenerating = ref(false);

async function fetchReports() {
    try {
        let response = await fetch(api + '/admin/reports', { credentials: 'include' });
        let data = await response.json();

        reports.value = data.reports || [];
    } catch (error) {
        console.error("Failed to fetch reports");
    }
}
async function generateReport() {
    isGenerating.value = true;
    jobMessage.value = 'Asking the server to start the report job...';

    try {
        let response = await fetch(api + '/admin/jobs/monthly-report', {
            method: 'POST',
            credentials: 'include'
        });
        
        let data = await response.json();
        jobMessage.value = data.message;
        
        await fetchReports();
    } catch (error) {
        jobMessage.value = 'Network error while trying to start the job.';
    }

    isGenerating.value = false;
}

function formatDateTime(value) {
    if (!value) return 'N/A';
    return String(value).replace('T', ' ').slice(0, 16);
}

onMounted(() => {
    fetchReports();
});
</script>