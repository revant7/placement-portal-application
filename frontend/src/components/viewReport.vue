<template>
    <div class="container my-4">
        <div class="d-flex justify-content-between align-items-center mb-4">
            <div>
                <h2 class="h3 mb-1 text-gray-800 fw-bold">Monthly Activity Report</h2>
                <p class="text-muted mb-0" v-if="reportData.month">
                    For {{ getMonthName(reportData.month) }} {{ reportData.year }}
                </p>
            </div>
            
            <router-link :to="{ name: 'admin_reports' }" class="btn btn-secondary shadow-sm">
                &larr; Back to List
            </router-link>
        </div>
        <div v-if="isLoading" class="text-center py-5">
            <p class="text-muted">Loading report data...</p>
        </div>
        <div class="row g-4" v-if="!isLoading">
            <div class="col-xl-3 col-md-6">
                <div class="card shadow-sm border-0 py-2 border-left-primary">
                    <div class="card-body">
                        <div class="text-xs fw-bold text-primary text-uppercase mb-1">New Students Joined</div>
                        <div class="h3 mb-0 fw-bold text-dark">
                            {{ reportData.summary?.summary_metrics?.new_students_count ?? 0 }}
                        </div>
                    </div>
                </div>
            </div>
            <div class="col-xl-3 col-md-6">
                <div class="card shadow-sm border-0 py-2 border-left-success">
                    <div class="card-body">
                        <div class="text-xs fw-bold text-success text-uppercase mb-1">Drives Hosted (Month)</div>
                        <div class="h3 mb-0 fw-bold text-dark">
                            {{ reportData.summary?.summary_metrics?.drives_this_month ?? 0 }}
                        </div>
                    </div>
                </div>
            </div>
            <div class="col-xl-3 col-md-6">
                <div class="card shadow-sm border-0 py-2 border-left-info">
                    <div class="card-body">
                        <div class="text-xs fw-bold text-info text-uppercase mb-1">Students Selected/Offered</div>
                        <div class="h3 mb-0 fw-bold text-dark">
                            {{ reportData.summary?.summary_metrics?.total_selected_or_offered ?? 0 }}
                        </div>
                    </div>
                </div>
            </div>
            <div class="col-xl-3 col-md-6">
                <div class="card shadow-sm border-0 py-2 border-left-warning">
                    <div class="card-body">
                        <div class="text-xs fw-bold text-warning text-uppercase mb-1">Shortlisted Applicants</div>
                        <div class="h3 mb-0 fw-bold text-dark">
                            {{ reportData.summary?.summary_metrics?.total_shortlisted ?? 0 }}
                        </div>
                    </div>
                </div>
            </div>
            <div class="col-12">
                <div class="card shadow-sm border-0 bg-light">
                    <div class="card-body py-3">
                        <div class="row text-center text-md-start g-3">
                            <div class="col-md-3">
                                <span class="text-muted small d-block">Platform Total Active Students:</span>
                                <strong class="text-dark">{{ reportData.summary?.summary_metrics?.total_active_students ?? 0 }}</strong>
                            </div>
                            <div class="col-md-3">
                                <span class="text-muted small d-block">Platform Total Approved Companies:</span>
                                <strong class="text-dark">{{ reportData.summary?.summary_metrics?.total_active_companies ?? 0 }}</strong>
                            </div>
                            <div class="col-md-3">
                                <span class="text-muted small d-block">Platform Total System Applications:</span>
                                <strong class="text-dark">{{ reportData.summary?.summary_metrics?.total_applications ?? 0 }}</strong>
                            </div>
                            <div class="col-md-3">
                                <span class="text-muted small d-block">Platform Total Historical Drives:</span>
                                <strong class="text-dark">{{ reportData.summary?.summary_metrics?.total_drives ?? 0 }}</strong>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
            <div class="col-md-6" v-if="reportData.summary?.new_students?.length">
                <div class="card shadow-sm border-0 h-100">
                    <div class="card-header bg-white border-bottom py-3">
                        <h5 class="mb-0 fw-bold">New Registrations (Students)</h5>
                    </div>
                    <div class="table-responsive">
                        <table class="table card-table table-hover table-sm mb-0 px-3">
                            <thead class="table-light">
                                <tr>
                                    <th>Name</th>
                                    <th>Course</th>
                                    <th>Branch</th>
                                </tr>
                            </thead>
                            <tbody>
                                <tr v-for="student in reportData.summary.new_students" :key="student.id">
                                    <td>{{ student.first_name }} {{ student.last_name }}</td>
                                    <td>{{ student.course }}</td>
                                    <td>{{ student.branch }}</td>
                                </tr>
                            </tbody>
                        </table>
                    </div>
                </div>
            </div>
            <div class="col-md-6" v-if="reportData.summary?.new_companies?.length">
                <div class="card shadow-sm border-0 h-100">
                    <div class="card-header bg-white border-bottom py-3">
                        <h5 class="mb-0 fw-bold">New Registrations (Companies)</h5>
                    </div>
                    <div class="table-responsive">
                        <table class="table card-table table-hover table-sm mb-0 px-3">
                            <thead class="table-light">
                                <tr>
                                    <th>Company Name</th>
                                    <th>HR Contact</th>
                                </tr>
                            </thead>
                            <tbody>
                                <tr v-for="company in reportData.summary.new_companies" :key="company.id">
                                    <td class="fw-bold">{{ company.company_name }}</td>
                                    <td>{{ company.hr_name }}</td>
                                </tr>
                            </tbody>
                        </table>
                    </div>
                </div>
            </div>

            <div class="col-12" v-if="reportData.summary?.shortlisted_applications?.length">
                <div class="card shadow-sm border-0">
                    <div class="card-header bg-white border-bottom py-3">
                        <h5 class="mb-0 fw-bold text-primary">Shortlisted Candidates</h5>
                    </div>
                    <div class="table-responsive">
                        <table class="table card-table table-hover mb-0 px-3">
                            <thead class="table-light">
                                <tr>
                                    <th>Student</th>
                                    <th>Position</th>
                                    <th>Company</th>
                                </tr>
                            </thead>
                            <tbody>
                                <tr v-for="app in reportData.summary.shortlisted_applications" :key="app.id">
                                    <td class="fw-bold">{{ app.student_name }}</td>
                                    <td>{{ app.job_title }}</td>
                                    <td>{{ app.company_name }}</td>
                                </tr>
                            </tbody>
                        </table>
                    </div>
                </div>
            </div>
            <div class="col-12" v-if="reportData.summary?.all_applications?.length">
                <div class="card shadow-sm border-0">
                    <div class="card-header bg-white border-bottom py-3">
                        <h5 class="mb-0 fw-bold">All Applications (This Month)</h5>
                    </div>
                    <div class="table-responsive">
                        <table class="table card-table table-vcenter text-nowrap mb-0 px-3">
                            <thead class="table-light">
                                <tr>
                                    <th>Date</th>
                                    <th>Student</th>
                                    <th>Position</th>
                                    <th>Company</th>
                                    <th>Status</th>
                                </tr>
                            </thead>
                            <tbody>
                                <tr v-for="app in reportData.summary.all_applications" :key="app.id">
                                    <td class="text-muted small">{{ formatDateTime(app.application_date) }}</td>
                                    <td>{{ app.student_name }}</td>
                                    <td>{{ app.job_title }}</td>
                                    <td>{{ app.company_name }}</td>
                                    <td>
                                        <span class="badge" :class="getStatusClass(app.status)">
                                            {{ app.status }}
                                        </span>
                                    </td>
                                </tr>
                            </tbody>
                        </table>
                    </div>
                </div>
            </div>

        </div>
    </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { useRoute } from 'vue-router';
import { api } from '@/auth';

const route = useRoute();
const reportData = ref({});
const isLoading = ref(true);

async function fetchReportDetails() {
    isLoading.value = true;
    let reportId = route.params.id;

    try {
        let response = await fetch(api + '/admin/jobs/monthly-report/' + reportId, { 
            credentials: 'include' 
        });
        
        let data = await response.json();
        console.log("Fetched report details:", data);
        reportData.value = data.reports || data || {};
    } catch (error) {
        console.error("Failed to fetch report details:", error);
    }
    
    isLoading.value = false;
}

function getMonthName(monthNum) {
    if (!monthNum) return '';
    const months = [
        "January", "February", "March", "April", "May", "June", 
        "July", "August", "September", "October", "November", "December"
    ];
    return months[monthNum - 1] || '';
}

function formatDateTime(value) {
    if (!value) return 'N/A';
    return String(value).replace('T', ' ').slice(0, 10); 
}

function getStatusClass(status) {
    switch (status) {
        case 'Selected': case 'Offered': return 'bg-success text-white';
        case 'Shortlisted': return 'bg-info text-dark';
        case 'Rejected': return 'bg-danger text-white';
        default: return 'bg-secondary text-white';
    }
}


onMounted(() => {
    fetchReportDetails();
});
</script>

<style scoped>
.border-left-primary { border-left: 4px solid #0d6efd; }
.border-left-success { border-left: 4px solid #198754; }
.border-left-info { border-left: 4px solid #0dcaf0; }
.border-left-warning { border-left: 4px solid #ffc107; }
.table th { font-size: 0.85rem; text-transform: uppercase; letter-spacing: 0.05em; color: #6c757d; }
</style>