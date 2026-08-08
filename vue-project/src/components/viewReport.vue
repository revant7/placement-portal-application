<template>
    <div class="container my-4">
        <div class="d-flex justify-content-between align-items-center mb-4">
            <div>
                <h2 class="h3 mb-1 text-gray-800 fw-bold">Report Details</h2>
                <p class="text-muted mb-0" v-if="reportData.month">
                    For {{ reportData.month }} {{ reportData.year }}
                </p>
            </div>
            
            <router-link :to="{ name: 'reports_list' }" class="btn btn-secondary shadow-sm">
                &larr; Back to List
            </router-link>
        </div>

        <div v-if="isLoading" class="text-center py-5">
            <p class="text-muted">Loading report data...</p>
        </div>
        
        <div class="row g-4" v-if="!isLoading && reportData.id">
            
           
            <div class="col-xl-4 col-md-6">
                <div class="card shadow-sm border-0 py-2 border-left-primary">
                    <div class="card-body">
                        <div class="text-xs fw-bold text-primary text-uppercase mb-1">New Students Registered</div>
                        <div class="h3 mb-0 fw-bold text-dark">{{ reportData.newStudents }}</div>
                    </div>
                </div>
            </div>
            <div class="col-xl-4 col-md-6">
                <div class="card shadow-sm border-0 py-2 border-left-success">
                    <div class="card-body">
                        <div class="text-xs fw-bold text-success text-uppercase mb-1">Placement Drives Hosted</div>
                        <div class="h3 mb-0 fw-bold text-dark">{{ reportData.drivesHosted }}</div>
                    </div>
                </div>
            </div>
            <div class="col-xl-4 col-md-6">
                <div class="card shadow-sm border-0 py-2 border-left-info">
                    <div class="card-body">
                        <div class="text-xs fw-bold text-info text-uppercase mb-1">Students Selected</div>
                        <div class="h3 mb-0 fw-bold text-dark">{{ reportData.studentsPlaced }}</div>
                    </div>
                </div>
            </div>

            <div class="col-12">
                <div class="card shadow-sm border-0">
                    <div class="card-header bg-white border-bottom py-3">
                        <h5 class="mb-0 fw-bold">Executive Summary</h5>
                    </div>
                    <div class="card-body">
                        <p>{{ reportData.summaryText }}</p>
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
        let response = await fetch(api + '/admin/reports/' + reportId, { 
            credentials: 'include' 
        });
        
        let data = await response.json();
        reportData.value = data.report || {};
        
    } catch (error) {
        console.error("Failed to fetch report details");
    }

    isLoading.value = false;
}

onMounted(() => {
    fetchReportDetails();
});
</script>

<style scoped>
/* Keeping your existing styles */
.border-left-primary { border-left: 4px solid #0d6efd; }
.border-left-success { border-left: 4px solid #198754; }
.border-left-info { border-left: 4px solid #0dcaf0; }
</style>

<!-- <script setup>
import {ref, onMounted } from 'vue'
async function fetchReport() {
    const response = await fetch(api + '', {
        method:
    })
    
}
onMounted(() => fetchReport())
</script> -->