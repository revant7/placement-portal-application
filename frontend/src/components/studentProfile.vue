<template>
    <div class="container my-4" id="student-profile-view">
        <div class="d-flex justify-content-between align-items-center mb-4">
            <h2 class="h3 mb-0 text-gray-800 fw-bold">My Profile</h2>
            <button v-if="loaded && profile && !isEditing" class="btn btn-outline-primary shadow-sm" type="button" @click="startEditing">
                Edit Profile
            </button>
        </div>

        <div v-if="loaded && profile && !isEditing" class="row g-4">
            <div class="col-lg-4">
                <div class="card shadow-sm border-0 text-center mb-4">
                    <div class="card-body pt-5 pb-4">
                        <img v-if="profile.profilePhotoUrl" :src="api + profile.profilePhotoUrl" class="profile-photo mx-auto mb-3 shadow-sm" alt="Profile photo">
                        <div v-else class="avatar-placeholder mx-auto mb-3 shadow-sm">
                            {{ initials }}
                        </div>
                        <h4 class="fw-bold mb-1">{{ profile.firstName }} {{ profile.lastName }}</h4>
                        <p class="text-muted mb-3">{{ profile.course }} {{ profile.branch }}</p>
                        <span class="badge bg-primary mb-3 px-3 py-2 rounded-pill shadow-sm">
                            Class of {{ formattedGraduationYear }}
                        </span>

                        <div class="mt-4 text-start">
                            <h6 class="fw-bold mb-2">Current Resume</h6>
                            <div class="resume-box p-3 rounded d-flex align-items-center justify-content-between">
                                <div class="d-flex align-items-center">
                                    <span class="fs-4 me-2">File</span>
                                    <div>
                                        <div class="fw-medium text-dark" style="font-size: 0.9rem;">
                                            {{ profile.resumeFilePath || 'No resume uploaded' }}
                                        </div>
                                    </div>
                                </div>
                                <button class="btn btn-sm btn-outline-secondary" type="button" :disabled="!profile.resumeFilePath" @click="downloadResume">
                                    Download
                                </button>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
            <div class="col-lg-8">
                <div class="card shadow-sm border-0 mb-4">
                    <div class="card-header bg-white border-bottom py-3">
                        <h5 class="mb-0 fw-bold">Professional Summary</h5>
                    </div>
                    <div class="card-body">
                        <p class="mb-0 text-secondary" style="line-height: 1.7;">
                            {{ profile.bio || 'No professional summary added yet.' }}
                        </p>
                    </div>
                </div>
                <div class="card shadow-sm border-0 mb-4">
                    <div class="card-header bg-white border-bottom py-3">
                        <h5 class="mb-0 fw-bold">Academic Information</h5>
                    </div>
                    <div class="card-body">
                        <div class="row mb-3">
                            <div class="col-sm-3 text-muted fw-semibold">Degree & Branch</div>
                            <div class="col-sm-9 fw-medium">{{ profile.course }} - {{ profile.branch }}</div>
                        </div>
                        <hr class="text-muted opacity-25">
                        <div class="row mb-3">
                            <div class="col-sm-3 text-muted fw-semibold">Current CGPA</div>
                            <div class="col-sm-9 fw-bold text-success">{{ profile.cgpa }} / 10.0</div>
                        </div>
                        <hr class="text-muted opacity-25">
                        <div class="row mb-0">
                            <div class="col-sm-3 text-muted fw-semibold">Graduation Year</div>
                            <div class="col-sm-9">{{ formattedGraduationYear }}</div>
                        </div>
                    </div>
                </div>
                <div class="card shadow-sm border-0">
                    <div class="card-header bg-white border-bottom py-3">
                        <h5 class="mb-0 fw-bold">Contact Details</h5>
                    </div>
                    <div class="card-body">
                        <div class="row mb-3">
                            <div class="col-sm-3 text-muted fw-semibold">Email Address</div>
                            <div class="col-sm-9">{{ profile.email || 'Not available' }}</div>
                        </div>
                        <hr class="text-muted opacity-25">
                        <div class="row mb-0">
                            <div class="col-sm-3 text-muted fw-semibold">Phone Number</div>
                            <div class="col-sm-9">+91 {{ profile.phoneNo }}</div>
                        </div>
                    </div>
                </div>
            </div>
        </div>

        <form v-else-if="loaded && profile && isEditing" class="card shadow-sm border-0" @submit.prevent="saveProfile">
            <div class="card-header bg-white border-bottom py-3">
                <h5 class="mb-0 fw-bold">Edit Profile</h5>
            </div>
            <div class="card-body">
                <div v-if="saveMessage" class="alert" :class="saveError ? 'alert-danger' : 'alert-success'">
                    {{ saveMessage }}
                </div>
                <div class="row g-3">
                    <div class="col-md-6">
                        <label class="form-label">First Name</label>
                        <input v-model="editForm.firstName" type="text" class="form-control">
                    </div>
                    <div class="col-md-6">
                        <label class="form-label">Last Name</label>
                        <input v-model="editForm.lastName" type="text" class="form-control">
                    </div>
                    <div class="col-md-6">
                        <label class="form-label">Phone Number</label>
                        <input v-model="editForm.phoneNo" type="text" class="form-control">
                    </div>
                    <div class="col-md-6">
                        <label class="form-label">CGPA</label>
                        <input v-model="editForm.cgpa" type="number" step="0.01" class="form-control">
                    </div>
                    <div class="col-md-6">
                        <label class="form-label">Course</label>
                        <input v-model="editForm.course" type="text" class="form-control">
                    </div>
                    <div class="col-md-6">
                        <label class="form-label">Branch</label>
                        <input v-model="editForm.branch" type="text" class="form-control">
                    </div>
                    <div class="col-md-6">
                        <label class="form-label">Graduation Year</label>
                        <input v-model="editForm.graduationYear" type="date" class="form-control">
                    </div>
                    <div class="col-md-6">
                        <label class="form-label">Date of Birth</label>
                        <input v-model="editForm.dateOfBirth" type="date" class="form-control">
                    </div>
                    <div class="col-12">
                        <label class="form-label">Bio</label>
                        <textarea v-model="editForm.bio" class="form-control" rows="3"></textarea>
                    </div>
                    <div class="col-12">
                        <label class="form-label">Address</label>
                        <input v-model="editForm.address" type="text" class="form-control">
                    </div>
                    <div class="col-md-6">
                        <label class="form-label">Profile Photo</label>
                        <input type="file" accept="image/*" class="form-control" @change="event => profilePhotoFile = event.target.files[0]">
                    </div>
                    <div class="col-md-6">
                        <label class="form-label">Resume</label>
                        <input type="file" accept=".pdf,.doc,.docx" class="form-control" @change="event => resumeFile = event.target.files[0]">
                    </div>
                </div>
            </div>
            <div class="card-footer bg-white d-flex justify-content-end gap-2">
                <button class="btn btn-outline-secondary" type="button" :disabled="saving" @click="cancelEditing">Cancel</button>
                <button class="btn btn-primary" type="submit" :disabled="saving">
                    {{ saving ? 'Saving...' : 'Save Profile' }}
                </button>
            </div>
        </form>

        <div v-else-if="loaded" class="alert alert-warning">
            {{ errorMessage || 'Student profile could not be loaded.' }}
        </div>
        <div v-else class="text-muted">
            Loading profile...
        </div>
    </div>
</template>

<script setup>
import { computed, onMounted, ref } from 'vue';
import { api } from '@/auth';

const profile = ref(null);
const loaded = ref(false);
const errorMessage = ref('');
const isEditing = ref(false);
const saving = ref(false);
const saveError = ref(false);
const saveMessage = ref('');
const editForm = ref({});
const resumeFile = ref(null);
const profilePhotoFile = ref(null);

const initials = computed(() => {
    const firstInitial = profile.value?.firstName?.charAt(0) || '';
    const lastInitial = profile.value?.lastName?.charAt(0) || '';
    return `${firstInitial}${lastInitial}`.toUpperCase() || 'ST';
});

const formattedGraduationYear = computed(() => {
    const value = profile.value?.graduationYear;
    if (!value) {
        return 'Not available';
    }
    return formatDateForInput(value).slice(0, 4);
});

function formatDateForInput(value) {
    if (!value) {
        return '';
    }
    const parsed = new Date(value);
    if (!Number.isNaN(parsed.getTime())) {
        return parsed.toISOString().slice(0, 10);
    }
    return String(value).slice(0, 10);
}

async function loadProfile() {
    try {
        const response = await fetch(api + '/student/profile', {
            credentials: 'include',
            method: 'GET'
        });
        const fetchedData = await response.json();

        if (response.ok) {
            profile.value = fetchedData.profile;
        } else {
            errorMessage.value = fetchedData.message;
        }
    } catch (error) {
        errorMessage.value = 'Unable to connect to the server.';
    } finally {
        loaded.value = true;
    }
}

function startEditing() {
    saveMessage.value = '';
    resumeFile.value = null;
    profilePhotoFile.value = null;
    editForm.value = {
        ...profile.value,
        graduationYear: formatDateForInput(profile.value.graduationYear),
        dateOfBirth: formatDateForInput(profile.value.dateOfBirth)
    };
    isEditing.value = true;
}

function cancelEditing() {
    isEditing.value = false;
    saveMessage.value = '';
}

async function saveProfile() {
    saving.value = true;
    saveError.value = false;
    saveMessage.value = '';

    const body = new FormData();
    body.append('data', JSON.stringify(editForm.value));
    if (resumeFile.value) {
        body.append('resume', resumeFile.value);
    }
    if (profilePhotoFile.value) {
        body.append('profilePhoto', profilePhotoFile.value);
    }

    try {
        const response = await fetch(api + '/student/profile', {
            credentials: 'include',
            method: 'POST',
            body
        });
        const result = await response.json();
        if (!response.ok) {
            throw new Error(result.message || 'Profile update failed.');
        }
        await loadProfile();
        isEditing.value = false;
        saveMessage.value = result.message;
    } catch (error) {
        saveError.value = true;
        saveMessage.value = error.message || 'Profile update failed.';
    } finally {
        saving.value = false;
    }
}

function downloadResume() {
    if (!profile.value?.resumeFilePath) {
        return;
    }
    window.location.href = api + '/student/profile/resume/' + profile.value.id;
}

onMounted(() => {
    loadProfile();
});
</script>

<style scoped>
.avatar-placeholder,
.profile-photo {
    width: 96px;
    height: 96px;
    border-radius: 50%;
}

.avatar-placeholder {
    display: flex;
    align-items: center;
    justify-content: center;
    background: #e9ecef;
    color: #495057;
    font-size: 1.75rem;
    font-weight: 700;
}

.profile-photo {
    object-fit: cover;
}
</style>
