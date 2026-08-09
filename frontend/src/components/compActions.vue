<template>
  <div class="card shadow border-0 action-modal-card">
    <div class="card-header bg-white border-bottom py-3 d-flex justify-content-between align-items-center action-modal-header">
      <h5 class="mb-0 fw-bold">
        <span v-if="mode === 'view'">View Company</span>
        <span v-if="mode === 'edit'">Edit Company Details</span>
        <span v-if="mode === 'delete'" class="text-danger">Remove Company</span>
      </h5>
      <button type="button" class="btn-close" aria-label="Close" @click="$emit('cancel')"></button>
    </div>

    <div class="card-body action-modal-body">
      <div v-if="mode === 'view'">
        <div class="row mb-3"><div class="col-sm-4 text-muted fw-semibold">Company Name</div><div class="col-sm-8 fw-bold">{{ company.companyName || 'N/A' }}</div></div>
        <div class="row mb-3"><div class="col-sm-4 text-muted fw-semibold">User ID</div><div class="col-sm-8">{{ company.userId || 'N/A' }}</div></div>
        <div class="row mb-3"><div class="col-sm-4 text-muted fw-semibold">Email</div><div class="col-sm-8">{{ company.email || 'N/A' }}</div></div>
        <div class="row mb-3"><div class="col-sm-4 text-muted fw-semibold">Account Status</div><div class="col-sm-8">{{ company.isActive ? 'Active' : 'Inactive' }}</div></div>
        <div class="row mb-3"><div class="col-sm-4 text-muted fw-semibold">Created At</div><div class="col-sm-8">{{ formatDateTime(company.createdAt) }}</div></div>
        <div class="row mb-3"><div class="col-sm-4 text-muted fw-semibold">HR Name</div><div class="col-sm-8">{{ company.hrName || 'N/A' }}</div></div>
        <div class="row mb-3"><div class="col-sm-4 text-muted fw-semibold">HR Contact</div><div class="col-sm-8">{{ company.hrContact || 'N/A' }}</div></div>
        <div class="row mb-3"><div class="col-sm-4 text-muted fw-semibold">Website</div><div class="col-sm-8">{{ company.website || 'N/A' }}</div></div>
        <div class="row mb-3"><div class="col-sm-4 text-muted fw-semibold">Address</div><div class="col-sm-8">{{ company.address || 'N/A' }}</div></div>
        <div class="row mb-3"><div class="col-sm-4 text-muted fw-semibold">Description</div><div class="col-sm-8">{{ company.description || 'N/A' }}</div></div>
        <div class="row mb-3">
          <div class="col-sm-4 text-muted fw-semibold">Status</div>
          <div class="col-sm-8"><span class="badge bg-primary">{{ company.approvalStatus || 'Pending' }}</span></div>
        </div>
        <div class="text-end mt-4">
          <button type="button" class="btn btn-light border" @click="$emit('cancel')">Close</button>
        </div>
      </div>

      <form v-if="mode === 'edit' || mode === 'add'" @submit.prevent="submitEdit">
        <div class="mb-3">
          <label class="form-label fw-semibold">Company Name</label>
          <input type="text" class="form-control" v-model="company.companyName" required>
        </div>
        <div class="row g-3 mb-3">
          <div class="col-md-6">
            <label class="form-label fw-semibold">Email</label>
            <input type="email" class="form-control" v-model="company.email" required>
          </div>
          <div class="col-md-6" v-if="mode === 'add'">
            <label class="form-label fw-semibold">Set Password</label>
            <input type="password" class="form-control" v-model="company.password" required>
          </div>
          <div class="col-md-6">
            <label class="form-label fw-semibold">Website</label>
            <input type="url" class="form-control" v-model="company.website">
          </div>
        </div>
        <div class="row g-3 mb-3">
          <div class="col-md-6">
            <label class="form-label fw-semibold">HR Contact Person</label>
            <input type="text" class="form-control" v-model="company.hrName" required>
          </div>
          <div class="col-md-6">
            <label class="form-label fw-semibold">HR Contact</label>
            <input type="text" class="form-control" v-model="company.hrContact" required>
          </div>
        </div>
        <div class="mb-3">
          <label class="form-label fw-semibold">Address</label>
          <textarea class="form-control" rows="2" v-model="company.address"></textarea>
        </div>
        <div class="mb-3">
          <label class="form-label fw-semibold">Description</label>
          <textarea class="form-control" rows="3" v-model="company.description"></textarea>
        </div>
        <div class="mb-3">
          <label class="form-label fw-semibold">Approval Status</label>
          <select class="form-select" v-model="company.approvalStatus">
            <option value="Pending">Pending</option>
            <option value="Approved">Approved</option>
            <option value="Rejected">Rejected</option>
            <option value="Blacklisted">Blacklisted</option>
          </select>
        </div>
        <div class="form-check form-switch mb-3">
          <input class="form-check-input" type="checkbox" role="switch" id="companyActiveSwitch" v-model="company.isActive">
          <label class="form-check-label fw-semibold" for="companyActiveSwitch">Account Active</label>
        </div>
        <div class="text-end mt-4">
          <button type="button" class="btn btn-light border me-2" @click="$emit('cancel')">Cancel</button>
          <button type="submit" class="btn btn-primary" v-if="mode === 'edit'">Update Company</button>
          <button type="button" class="btn btn-primary" @click="submitAdd" v-else>Add Company</button>
        </div>
      </form>

      <div v-if="mode === 'delete'" class="text-center py-4">
        <h5 class="fw-bold text-danger mb-3">Delete {{ company.companyName }}?</h5>
        <p class="text-muted">Deleting this company also removes its placement drives and related applications.</p>
        <button class="btn btn-light border me-2" @click="$emit('cancel')">Cancel</button>
        <button class="btn btn-danger" @click="submitDelete">Confirm Deletion</button>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  props: ['mode', 'companyData'],
  emits: ['cancel', 'save', 'confirm-delete', 'add'],
  data() {
    return { company: { ...this.companyData } };
  },
  watch: {
    companyData: {
      handler(value) {
        this.company = { ...value };
      },
      deep: true
    }
  },
  methods: {
    formatDateTime(value) {
      if (!value) return 'N/A';
      return String(value).replace('T', ' ').slice(0, 16);
    },
    submitEdit() { this.$emit('save', this.company); },
    submitDelete() { this.$emit('confirm-delete', this.company.id); }, 
    submitAdd() { this.$emit('add', this.company) }
  }
};
</script>

<style scoped>
.action-modal-card { max-height: min(88vh, 760px); overflow: hidden; }
.action-modal-header { position: sticky; top: 0; z-index: 2; }
.action-modal-body { max-height: calc(min(88vh, 760px) - 68px); overflow-y: auto; }
</style>
