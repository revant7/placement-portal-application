<template>
  <div class="card shadow border-0 action-modal-card">
    <div class="card-header bg-white border-bottom py-3 d-flex justify-content-between align-items-center action-modal-header">
      <h5 class="mb-0 fw-bold">
        <span v-if="mode === 'view'">Drive Details</span>
        <span v-if="mode === 'edit'">Modify Placement Drive</span>
        <span v-if="mode === 'delete'" class="text-danger">Delete Drive</span>
      </h5>
      <button type="button" class="btn-close" aria-label="Close" @click="$emit('cancel')"></button>
    </div>

    <div class="card-body action-modal-body">
      <div v-if="mode === 'view'">
        <h5 class="fw-bold text-primary">{{ drive.jobTitle }}</h5>
        <p class="text-muted small mb-4">{{ drive.jobDescription || 'No description provided.' }}</p>
        <div class="row mb-2"><div class="col-sm-4 fw-semibold text-muted">Company</div><div class="col-sm-8">{{ drive.companyName || 'N/A' }}</div></div>
        <div class="row mb-2"><div class="col-sm-4 fw-semibold text-muted">Company ID</div><div class="col-sm-8">{{ drive.companyId || 'N/A' }}</div></div>
        <div class="row mb-2"><div class="col-sm-4 fw-semibold text-muted">CTC</div><div class="col-sm-8">{{ drive.ctc }} LPA</div></div>
        <div class="row mb-2"><div class="col-sm-4 fw-semibold text-muted">Type</div><div class="col-sm-8">{{ drive.jobType || 'N/A' }}</div></div>
        <div class="row mb-2"><div class="col-sm-4 fw-semibold text-muted">Locations</div><div class="col-sm-8">{{ drive.locations || 'N/A' }}</div></div>
        <div class="row mb-2"><div class="col-sm-4 fw-semibold text-muted">Eligible Branches</div><div class="col-sm-8">{{ drive.eligibleBranches || 'N/A' }}</div></div>
        <div class="row mb-2"><div class="col-sm-4 fw-semibold text-muted">Eligible Year</div><div class="col-sm-8">{{ drive.eligibleYear || 'N/A' }}</div></div>
        <div class="row mb-2"><div class="col-sm-4 fw-semibold text-muted">Min CGPA</div><div class="col-sm-8">{{ drive.minCgpa ?? 'N/A' }}</div></div>
        <div class="row mb-2"><div class="col-sm-4 fw-semibold text-muted">Deadline</div><div class="col-sm-8">{{ formatDateTime(drive.applicationDeadline) }}</div></div>
        <div class="row mb-2"><div class="col-sm-4 fw-semibold text-muted">Created At</div><div class="col-sm-8">{{ formatDateTime(drive.createdAt) }}</div></div>
        <div class="row mb-2"><div class="col-sm-4 fw-semibold text-muted">Status</div><div class="col-sm-8"><span class="badge bg-primary">{{ drive.status }}</span></div></div>
        <div class="text-end mt-4">
          <button type="button" class="btn btn-light border" @click="$emit('cancel')">Close</button>
        </div>
      </div>

      <form v-if="mode === 'edit' || mode === 'add'" @submit.prevent="submitEdit">
        <div class="row g-3 mb-3">
          <div class="col-md-8" v-if="mode === 'add'">
            <label class="form-label fw-semibold">Company ID</label>
            <input type="number" class="form-control" v-model="drive.companyId" required>
          </div>
          <div class="col-md-8">
            <label class="form-label fw-semibold">Job Title</label>
            <input type="text" class="form-control" v-model="drive.jobTitle" required>
          </div>
          <div class="col-md-4">
            <label class="form-label fw-semibold">Status</label>
            <select class="form-select" v-model="drive.status">
              <option value="Pending">Pending</option>
              <option value="Approved">Approved</option>
              <option value="Rejected">Rejected</option>
              <option value="Closed">Closed</option>
            </select>
          </div>
        </div>
        <div class="mb-3">
          <label class="form-label fw-semibold">Job Description</label>
          <textarea class="form-control" rows="4" v-model="drive.jobDescription" required></textarea>
        </div>
        <div class="row g-3 mb-3">
          <div class="col-md-4">
            <label class="form-label fw-semibold">CTC (LPA)</label>
            <input type="number" step="0.1" class="form-control" v-model="drive.ctc" required>
          </div>
          <div class="col-md-4">
            <label class="form-label fw-semibold">Job Type</label>
            <input type="text" class="form-control" v-model="drive.jobType" required>
          </div>
          <div class="col-md-4">
            <label class="form-label fw-semibold">Deadline</label>
            <input type="datetime-local" class="form-control" v-model="formattedDeadline" required>
          </div>
        </div>
        <div class="row g-3 mb-3">
          <div class="col-md-6">
            <label class="form-label fw-semibold">Eligible Branches</label>
            <input type="text" class="form-control" v-model="drive.eligibleBranches">
          </div>
          <div class="col-md-3">
            <label class="form-label fw-semibold">Min CGPA</label>
            <input type="number" step="0.1" class="form-control" v-model="drive.minCgpa">
          </div>
          <div class="col-md-3">
            <label class="form-label fw-semibold">Eligible Year</label>
            <input type="number" class="form-control" v-model="drive.eligibleYear">
          </div>
        </div>
        <div class="mb-3">
          <label class="form-label fw-semibold">Locations</label>
          <input type="text" class="form-control" v-model="drive.locations" required>
        </div>
        <div class="text-end mt-4">
          <button type="button" class="btn btn-light border me-2" @click="$emit('cancel')">Cancel</button>
          <button type="submit" class="btn btn-primary" v-if="mode === 'edit'">Save Drive</button>
          <button type="submit" class="btn btn-primary" @click="submitAdd" v-else>+ Add Drive</button>
        </div>
      </form>

      <div v-if="mode === 'delete'" class="text-center py-4">
        <h5 class="fw-bold mb-3">Delete Drive: {{ drive.jobTitle }}?</h5>
        <p class="text-muted">This also removes all applications submitted for this drive.</p>
        <button class="btn btn-light border me-2" @click="$emit('cancel')">Cancel</button>
        <button class="btn btn-danger" @click="submitDelete">Delete</button>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  props: ['mode', 'driveData'],
  emits: ['cancel', 'save', 'confirm-delete', 'add'],
  data() {
    return { drive: { ...this.driveData } };
  },
  watch: {
    driveData: {
      handler(value) {
        this.drive = { ...value };
      },
      deep: true
    }
  },
  computed: {
    formattedDeadline: {
      get() {
        if (!this.drive.applicationDeadline) return '';
        return String(this.drive.applicationDeadline).slice(0, 16);
      },
      set(value) {
        this.drive.applicationDeadline = value;
      }
    }
  },
  methods: {
    formatDateTime(value) {
      if (!value) return 'N/A';
      return String(value).replace('T', ' ').slice(0, 16);
    },
    submitEdit() { this.$emit('save', this.drive); },
    submitDelete() { this.$emit('confirm-delete', this.drive.id); }, 
    submitAdd() { this.$emit('add', this.drive) }
  }
};
</script>

<style scoped>
.action-modal-card { max-height: min(88vh, 760px); overflow: hidden; }
.action-modal-header { position: sticky; top: 0; z-index: 2; }
.action-modal-body { max-height: calc(min(88vh, 760px) - 68px); overflow-y: auto; }
</style>
