<template>
    <div class="container my-4" id="create-drive-view">
        <div class="d-flex justify-content-between align-items-center mb-4">
            <div>
                <h2 class="h3 mb-1 text-gray-800 fw-bold">Create Placement Drive</h2>
                <p class="text-muted mb-0">Publish a new job opportunity for campus students. Note: Requires Admin
                    approval.</p>
            </div>
            <router-link :to="{ name: 'company_dashboard' }">
                <button class="btn btn-outline-secondary shadow-sm">
                    ← Back to Dashboard
                </button>
            </router-link>
        </div>

        <div class="row justify-content-center">
            <div class="col-lg-10">
                <div v-if="approvalStatus && approvalStatus !== 'Approved'" class="alert alert-warning">
                    Your company profile is {{ approvalStatus }}. You can create placement drives after admin approval.
                </div>
                <div v-if="message" class="alert" :class="messageType === 'error' ? 'alert-danger' : 'alert-success'">
                    {{ message }}
                </div>
                <div class="card shadow-sm border-0">
                    <div class="card-body p-5">
                        <form>
                            <h5 class="fw-bold mb-4 text-primary border-bottom pb-2">Role & Responsibilities</h5>

                            <div class="row mb-4">
                                <div class="col-md-12">
                                    <label class="form-label fw-semibold">Job Title <span
                                            class="text-danger">*</span></label>
                                    <input type="text" class="form-control"
                                        placeholder="e.g., Software Development Engineer" v-model="data.jobTitle" required>
                                </div>
                            </div>

                            <div class="row mb-4">
                                <div class="col-md-12">
                                    <label class="form-label fw-semibold">Job Description <span
                                            class="text-danger">*</span></label>
                                    <textarea class="form-control" rows="5"
                                        placeholder="Detail the role, daily responsibilities, and expected skills..."
                                        v-model="data.jobDescription" required></textarea>
                                </div>
                            </div>

                            <h5 class="fw-bold mb-4 mt-5 text-primary border-bottom pb-2">Additional Details</h5>

                            <div class="row mb-4 g-3">
                                <div class="col-md-4">
                                    <label class="form-label fw-semibold">Job Type <span
                                            class="text-danger">*</span></label>
                                    <select class="form-select" v-model="data.jobType" required>
                                        <option value="" selected disabled>Select Type</option>
                                        <option value="Full-Time">Full-Time</option>
                                        <option value="Internship">Internship</option>
                                        <option value="Internship + PPO">Internship + PPO</option>
                                        <option value="Contract">Contract</option>
                                    </select>
                                </div>
                                <div class="col-md-4">
                                    <label class="form-label fw-semibold">CTC (in LPA) <span
                                            class="text-danger">*</span></label>
                                    <input type="number" step="0.1" min="0" class="form-control"
                                        v-model="data.ctc" placeholder="e.g., 12.5" required>
                                </div>
                                <div class="col-md-4">
                                    <label class="form-label fw-semibold">Location(s) <span
                                            class="text-danger">*</span></label>
                                    <input type="text" class="form-control"
                                        v-model="data.locations" placeholder="e.g., Bangalore, Gurugram, Remote" required>
                                </div>
                            </div>

                            <h5 class="fw-bold mb-4 mt-5 text-primary border-bottom pb-2">Eligibility Criteria</h5>

                            <div class="row mb-4 g-3">
                                <div class="col-md-6">
                                    <label class="form-label fw-semibold">Eligible Branches <span
                                            class="text-danger">*</span></label>
                                    <input type="text" class="form-control" v-model="data.eligibleBranches" placeholder="e.g., CSE, IT, ECE" required>
                                    <div class="form-text">Comma-separated list of allowed branches.</div>
                                </div>
                                <div class="col-md-6">
                                    <label class="form-label fw-semibold">Target Graduation Year <span
                                            class="text-danger">*</span></label>
                                    <select class="form-select" v-model="data.targetGraduationYear" required>
                                        <option value="" selected disabled>Select Year</option>
                                        <option value="2025">2025</option>
                                        <option value="2026">2026</option>
                                        <option value="2027">2027</option>
                                    </select>
                                </div>
                            </div>

                            <div class="row mb-4 g-3">
                                <div class="col-md-6">
                                    <label class="form-label fw-semibold">Minimum CGPA <span
                                            class="text-danger">*</span></label>
                                    <input type="number" step="0.1" min="0" max="10" class="form-control"
                                        v-model="data.minimumCgpa" placeholder="e.g., 7.5" required>
                                </div>
                                <div class="col-md-6">
                                    <label class="form-label fw-semibold">Application Deadline <span
                                            class="text-danger">*</span></label>
                                    <input type="datetime-local" class="form-control" v-model="data.applicationDeadline" required>
                                </div>
                            </div>

                            <hr class="my-4">

                            <div class="d-flex justify-content-end gap-2">
                                <router-link :to="{ name: 'company_dashboard' }">
                                    <button type="button" class="btn btn-light border px-4">Cancel</button>
                                </router-link>
                                <button type="submit" v-on:click.prevent="submitDrive" class="btn btn-primary px-4"
                                    :disabled="approvalStatus !== 'Approved'">Submit for Approval</button>
                            </div>
                        </form>
                    </div>
                </div>
            </div>
        </div>
    </div>
</template>

<script setup>
import { onMounted, reactive, ref } from 'vue';
import { api } from '@/auth';
const approvalStatus = ref("")
const message = ref("")
const messageType = ref("success")
const data = reactive({
    jobTitle: "",
    jobDescription: "",
    jobType: "",
    ctc: "",
    locations: "",
    eligibleBranches: "",
    targetGraduationYear: "",
    minimumCgpa: "",
    applicationDeadline: "",
});

async function checkCompanyApproval() {
    const response = await fetch(api + '/company/profile', {
        method: 'GET',
        credentials: 'include',
    })
    const fetched_data = await response.json()
    if (response.ok) {
        approvalStatus.value = fetched_data.profile.approvalStatus
    } else {
        message.value = fetched_data.message
        messageType.value = "error"
    }
}

async function submitDrive() {
    const response = await fetch(api + '/company/create-drive',
        {
            headers: {
                "Content-Type": "application/json",
                "x-api-key": "iitm-placement-portal-project"
            },
            credentials: 'include',
            method: 'POST',
            body: JSON.stringify(data)
        })
    console.log(data)
    const fetched_data = await response.json()
    if (response.ok) {
        message.value = fetched_data.message
        messageType.value = "success"
        console.log(fetched_data)
    } else {
        message.value = fetched_data.message || "Placement drive could not be created."
        messageType.value = "error"
        console.log(fetched_data)
    }
}

onMounted(() => {
    checkCompanyApproval()
})

</script>   
