<template>
  <div class="card shadow border-0 action-modal-card">
    <div
      class="card-header bg-white border-bottom py-3 d-flex justify-content-between align-items-center action-modal-header">
      <h5 class="mb-0 fw-bold">
        <span v-if="mode === 'view'">View Student Details</span>
        <span v-if="mode === 'edit'">Edit Student</span>
        <span v-if="mode === 'delete'" class="text-danger">Delete Student</span>
      </h5>
      <button type="button" class="btn-close" aria-label="Close" @click="$emit('cancel')"></button>
    </div>

    <div class="card-body action-modal-body">
      <div v-if="mode === 'view'">
        <div class="d-flex align-items-center mb-4" v-if="student.profilePhoto">
          <img :src="api + '/student/profile/photo/' + student.id + '/' + student.profilePhoto" alt="Profile"
            class="rounded-circle me-3" style="width: 60px; height: 60px; object-fit: cover;">
          <div>
            <h5 class="mb-0 fw-bold">{{ student.firstName }} {{ student.lastName }}</h5>
            <div class="text-muted small">{{ student.email }}</div>
          </div>
        </div>
        <div class="row mb-3" v-else>
          <div class="col-sm-4 text-muted fw-semibold">Full Name</div>
          <div class="col-sm-8">{{ student.firstName }} {{ student.lastName }}</div>
        </div>
        <div class="row mb-3">
          <div class="col-sm-4 text-muted fw-semibold">Email</div>
          <div class="col-sm-8">{{ student.email || 'N/A' }}</div>
        </div>
        <div class="row mb-3">
          <div class="col-sm-4 text-muted fw-semibold">User ID</div>
          <div class="col-sm-8">{{ student.userId || 'N/A' }}</div>
        </div>
        <div class="row mb-3">
          <div class="col-sm-4 text-muted fw-semibold">Account Status</div>
          <div class="col-sm-8">{{ student.isActive ? 'Active' : 'Inactive' }}</div>
        </div>
        <div class="row mb-3">
          <div class="col-sm-4 text-muted fw-semibold">Created At</div>
          <div class="col-sm-8">{{ formatDate(student.createdAt) }}</div>
        </div>
        <div class="row mb-3">
          <div class="col-sm-4 text-muted fw-semibold">Phone</div>
          <div class="col-sm-8">{{ student.phone || 'N/A' }}</div>
        </div>
        <div class="row mb-3">
          <div class="col-sm-4 text-muted fw-semibold">Gender</div>
          <div class="col-sm-8">{{ student.gender || 'N/A' }}</div>
        </div>
        <div class="row mb-3">
          <div class="col-sm-4 text-muted fw-semibold">Date of Birth</div>
          <div class="col-sm-8">{{ formatDate(student.dob) }}</div>
        </div>
        <div class="row mb-3">
          <div class="col-sm-4 text-muted fw-semibold">Course</div>
          <div class="col-sm-8">{{ student.course || 'N/A' }}</div>
        </div>
        <div class="row mb-3">
          <div class="col-sm-4 text-muted fw-semibold">Branch</div>
          <div class="col-sm-8">{{ student.branch || 'N/A' }}</div>
        </div>
        <div class="row mb-3">
          <div class="col-sm-4 text-muted fw-semibold">CGPA</div>
          <div class="col-sm-8">{{ student.cgpa || 'N/A' }}</div>
        </div>
        <div class="row mb-3">
          <div class="col-sm-4 text-muted fw-semibold">Graduation Year</div>
          <div class="col-sm-8">{{ formatDate(student.graduationYear) }}</div>
        </div>
        <div class="row mb-3">
          <div class="col-sm-4 text-muted fw-semibold">Address</div>
          <div class="col-sm-8">{{ student.address || 'N/A' }}</div>
        </div>
        <div class="row mb-3">
          <div class="col-sm-4 text-muted fw-semibold">Bio</div>
          <div class="col-sm-8">{{ student.bio || 'N/A' }}</div>
        </div>
        <div class="row mb-3 align-items-center">
          <div class="col-sm-4 text-muted fw-semibold">Resume File</div>
          <div class="col-sm-8 d-flex align-items-center gap-3">
            <span class="text-truncate text-muted">{{ student.resume || 'N/A' }}</span>
            <a v-if="student.resume" :href="api + '/student/profile/resume/' + student.id" download target="_blank"
              class="btn btn-sm btn-outline-primary">
              <i class="bi bi-download me-1"></i> Download
            </a>
          </div>
        </div>

        <div class="row mb-3 align-items-center">
          <div class="col-sm-4 text-muted fw-semibold">Profile Photo</div>
          <div class="col-sm-8 d-flex align-items-center gap-3">
            <span class="text-truncate text-muted">{{ student.profilePhoto || 'N/A' }}</span>
            <a v-if="student.profilePhoto"
              :href="api + '/student/profile/photo/' + student.id + '/' + student.profilePhoto" download target="_blank"
              class="btn btn-sm btn-outline-primary">
              <i class="bi bi-download me-1"></i> Download
            </a>
          </div>
        </div>
        <div class="text-end mt-4">
          <button type="button" class="btn btn-light border" @click="$emit('cancel')">Close</button>
        </div>
      </div>

      <form v-if="mode === 'edit' || mode === 'add'" @submit.prevent="submitEdit">
        <h6 class="fw-bold text-primary mb-3 border-bottom pb-2">Personal Information</h6>
        <div class="row g-3 mb-3">
          <div class="col-md-6">
            <label class="form-label fw-semibold">First Name</label>
            <input type="text" class="form-control" v-model="student.firstName" required>
          </div>
          <div class="col-md-6">
            <label class="form-label fw-semibold">Last Name</label>
            <input type="text" class="form-control" v-model="student.lastName">
          </div>
        </div>

        <div class="row g-3 mb-3">
          <div class="col-md-6">
            <label class="form-label fw-semibold">Email</label>
            <input type="email" class="form-control" v-model="student.email" required>
          </div>
          <div class="col-md-6" v-if="mode === 'add'">
            <label class="form-label fw-semibold">Password</label>
            <input type="password" class="form-control" v-model="student.password" required>
          </div>
          <div class="col-md-6">
            <label class="form-label fw-semibold">Phone</label>
            <input type="tel" class="form-control" v-model="student.phone" required>
          </div>
        </div>

        <div class="row g-3 mb-4">
          <div class="col-md-6">
            <label class="form-label fw-semibold">Gender</label>
            <select class="form-select" v-model="student.gender">
              <option value="Male">Male</option>
              <option value="Female">Female</option>
              <option value="Other">Other</option>
              <option value="Prefer not to say">Prefer not to say</option>
            </select>
          </div>
          <div class="col-md-6">
            <label class="form-label fw-semibold">Date of Birth</label>
            <input type="date" class="form-control" v-model="formattedDob">
          </div>
        </div>
        <div class="form-check form-switch mb-4">
          <input class="form-check-input" type="checkbox" role="switch" id="studentActiveSwitch"
            v-model="student.isActive">
          <label class="form-check-label fw-semibold" for="studentActiveSwitch">Account Active</label>
        </div>

        <h6 class="fw-bold text-primary mb-3 border-bottom pb-2">Academic Information</h6>
        <div class="row g-3 mb-3">
          <div class="col-md-4">
            <label class="form-label fw-semibold">Course</label>
            <input type="text" class="form-control" v-model="student.course" required>
          </div>
          <div class="col-md-4">
            <label class="form-label fw-semibold">Branch</label>
            <input type="text" class="form-control" v-model="student.branch" required>
          </div>
          <div class="col-md-4">
            <label class="form-label fw-semibold">CGPA</label>
            <input type="number" step="0.01" min="0" max="10" class="form-control" v-model="student.cgpa" required>
          </div>
        </div>

        <div class="row g-3 mb-4">
          <div class="col-md-6">
            <label class="form-label fw-semibold">Graduation Year</label>
            <input type="date" class="form-control" v-model="formattedGradYear">
          </div>
          <div class="col-md-6">
            <label class="form-label fw-semibold">Resume File</label>
            <input type="text" class="form-control" v-model="student.resume">
          </div>
        </div>

        <h6 class="fw-bold text-primary mb-3 border-bottom pb-2">Profile</h6>
        <div class="mb-3">
          <label class="form-label fw-semibold">Bio</label>
          <textarea class="form-control" rows="3" v-model="student.bio"></textarea>
        </div>
        <div class="mb-3">
          <label class="form-label fw-semibold">Address</label>
          <textarea class="form-control" rows="2" v-model="student.address"></textarea>
        </div>
        <div class="mb-3">
          <label class="form-label fw-semibold">Profile Photo File</label>
          <input type="text" class="form-control" v-model="student.profilePhoto">
        </div>

        <div class="text-end mt-4">
          <button type="button" class="btn btn-light border me-2" @click="$emit('cancel')">Cancel</button>
          <button type="submit" class="btn btn-primary" v-if="mode === 'edit'">Save Changes</button>
          <button type="button" class="btn btn-primary" @click="submitAdd" v-else>+ Add Student</button>
        </div>
      </form>

      <div v-if="mode === 'delete'" class="text-center py-4">
        <div class="fs-1 mb-3 text-warning">!</div>
        <h5 class="fw-bold">Are you absolutely sure?</h5>
        <p class="text-muted">This will permanently delete <strong>{{ student.firstName }} {{ student.lastName
            }}</strong> and related placement applications.</p>
        <div class="mt-4">
          <button class="btn btn-light border me-2" @click="$emit('cancel')">Cancel</button>
          <button class="btn btn-danger" @click="submitDelete">Yes, Delete Student</button>
        </div>
      </div>
    </div>
  </div>
</template>


<script setup>
import { api } from '../auth.js';
</script>

<script>
export default {
  props: ['mode', 'studentData'],
  emits: ['cancel', 'save', 'confirm-delete', 'add'],
  data() {
    return {
      student: { ...this.studentData }
    };
  },
  watch: {
    studentData: {
      handler(value) {
        this.student = { ...value };
      },
      deep: true
    }
  },
  computed: {
    formattedDob: {
      get() {
        return this.toDateInput(this.student.dob);
      },
      set(val) {
        this.student.dob = val;
      }
    },
    formattedGradYear: {
      get() {
        return this.toDateInput(this.student.graduationYear);
      },
      set(val) {
        this.student.graduationYear = val;
      }
    }
  },
  methods: {
    toDateInput(dateStr) {
      if (!dateStr) return '';
      return String(dateStr).split('T')[0];
    },
    formatDate(dateStr) {
      return this.toDateInput(dateStr) || 'N/A';
    },
    submitEdit() {
      this.$emit('save', this.student);
    },
    submitDelete() {
      this.$emit('confirm-delete', this.student.id);
    },
    submitAdd() { this.$emit('add', this.student) }
  }
};
</script>

<style scoped>
.action-modal-card {
  max-height: min(88vh, 760px);
  overflow: hidden;
}

.action-modal-header {
  position: sticky;
  top: 0;
  z-index: 2;
}

.action-modal-body {
  max-height: calc(min(88vh, 760px) - 68px);
  overflow-y: auto;
}
</style>
