<template>
  <div class="card shadow border-0 action-modal-card">
    <div
      class="card-header bg-white border-bottom py-3 d-flex justify-content-between align-items-center action-modal-header">
      <h5 class="mb-0 fw-bold">
        <span v-if="mode === 'view'">Application Overview</span>
        <span v-if="mode === 'edit'">Update Status</span>
        <span v-if="mode === 'delete'" class="text-danger">Delete Record</span>
      </h5>
      <button type="button" class="btn-close" aria-label="Close" @click="$emit('cancel')"></button>
    </div>

    <div class="card-body action-modal-body">
      <div v-if="mode === 'view'">
        <div class="row mb-3">
          <div class="col-sm-4 fw-semibold text-muted">Application ID</div>
          <div class="col-sm-8">{{ application.id }}</div>
        </div>
        <div class="row mb-3">
          <div class="col-sm-4 fw-semibold text-muted">Student</div>
          <div class="col-sm-8">{{ application.studentName || 'N/A' }}</div>
        </div>
        <div class="row mb-3">
          <div class="col-sm-4 fw-semibold text-muted">Student ID</div>
          <div class="col-sm-8">{{ application.studentId || 'N/A' }}</div>
        </div>
        <div class="row mb-3">
          <div class="col-sm-4 fw-semibold text-muted">Drive ID</div>
          <div class="col-sm-8">{{ application.driveId || 'N/A' }}</div>
        </div>
        <div class="row mb-3">
          <div class="col-sm-4 fw-semibold text-muted">Drive</div>
          <div class="col-sm-8">{{ application.jobTitle || 'N/A' }}</div>
        </div>
        <div class="row mb-3">
          <div class="col-sm-4 fw-semibold text-muted">Company</div>
          <div class="col-sm-8">{{ application.companyName || 'N/A' }}</div>
        </div>
        <div class="row mb-3">
          <div class="col-sm-4 fw-semibold text-muted">Applied At</div>
          <div class="col-sm-8">{{ formatDateTime(application.appliedAt) }}</div>
        </div>
        <div class="row mb-3">
          <div class="col-sm-4 fw-semibold text-muted">Status</div>
          <div class="col-sm-8"><span class="badge bg-primary">{{ application.status }}</span></div>
        </div>
        <div class="text-end mt-4">
          <button type="button" class="btn btn-light border" @click="$emit('cancel')">Close</button>
        </div>
      </div>

      <form v-if="mode === 'edit' || mode === 'add'" @submit.prevent="submitEdit">
        <div class="col-md-8">
          <label class="form-label fw-semibold" v-if="mode === 'add'">Student ID</label>
          <input type="number" class="form-control" v-model="application.studentId" required>
        </div>
        <div class="col-md-8">
          <label class="form-label fw-semibold" v-if="mode === 'add'">Drive ID</label>
          <input type="number" class="form-control" v-model="application.driveId" required>
        </div>
        <div class="mb-3">
          <label class="form-label fw-semibold">Application Status</label>
          <select class="form-select" v-model="application.status">
            <option value="Applied">Applied</option>
            <option value="Shortlisted">Shortlisted</option>
            <option value="Selected">Selected</option>
            <option value="Rejected">Rejected</option>
          </select>
        </div>
        <div class="text-muted small mb-3" v-if="mode === 'edit'">
          {{ application.studentName }} for {{ application.jobTitle }} at {{ application.companyName }}
        </div>
        <div class="text-end mt-4">
          <button type="button" class="btn btn-light border me-2" @click="$emit('cancel')">Cancel</button>
          <button type="submit" class="btn btn-primary" v-if="mode === 'edit'">Update Application</button>
          <button type="button" class="btn btn-primary" @click="submitAdd" v-else>+ Add Application</button>
        </div>
      </form>

      <div v-if="mode === 'delete'" class="text-center py-4">
        <h5 class="fw-bold mb-3">Remove Application?</h5>
        <p class="text-muted">This removes the application record for {{ application.studentName || 'this student' }}
          entirely.</p>
        <button class="btn btn-light border me-2" @click="$emit('cancel')">Cancel</button>
        <button class="btn btn-danger" @click="submitDelete">Delete Application</button>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  props: ['mode', 'applicationData'],
  emits: ['cancel', 'save', 'confirm-delete', 'add'],
  data() {
    return { application: { ...this.applicationData } };
  },
  watch: {
    applicationData: {
      handler(value) {
        this.application = { ...value };
      },
      deep: true
    }
  },
  methods: {
    formatDateTime(value) {
      if (!value) return 'N/A';
      return String(value).replace('T', ' ').slice(0, 16);
    },
    submitEdit() { this.$emit('save', this.application); },
    submitDelete() { this.$emit('confirm-delete', this.application.id); },
    submitAdd() { this.$emit('add', this.application) }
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
