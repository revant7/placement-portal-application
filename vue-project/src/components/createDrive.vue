<template>
    <div class="container my-4" id="create-drive-view">
        <div class="d-flex justify-content-between align-items-center mb-4">
            <div>
                <h2 class="h3 mb-1 text-gray-800 fw-bold">Create Placement Drive</h2>
                <p class="text-muted mb-0">Publish a new job opportunity for campus students. Note: Requires Admin
                    approval.</p>
            </div>
            <router-link :to="{name: 'company_dashboard'}">
            <button class="btn btn-outline-secondary shadow-sm">
                ← Back to Dashboard
            </button>
            </router-link>
        </div>

        <div class="row justify-content-center">
            <div class="col-lg-10">
                <div class="card shadow-sm border-0">
                    <div class="card-body p-5">
                        <form>
                            <h5 class="fw-bold mb-4 text-primary border-bottom pb-2">Role & Responsibilities</h5>

                            <div class="row mb-4">
                                <div class="col-md-12">
                                    <label class="form-label fw-semibold">Job Title <span
                                            class="text-danger">*</span></label>
                                    <input type="text" class="form-control"
                                        placeholder="e.g., Software Development Engineer" required>
                                </div>
                            </div>

                            <div class="row mb-4">
                                <div class="col-md-12">
                                    <label class="form-label fw-semibold">Job Description <span
                                            class="text-danger">*</span></label>
                                    <textarea class="form-control" rows="5"
                                        placeholder="Detail the role, daily responsibilities, and expected skills..."
                                        required></textarea>
                                </div>
                            </div>

                            <h5 class="fw-bold mb-4 mt-5 text-primary border-bottom pb-2">Eligibility Criteria</h5>

                            <div class="row mb-4 g-3">
                                <div class="col-md-6">
                                    <label class="form-label fw-semibold">Eligible Branches <span
                                            class="text-danger">*</span></label>
                                    <input type="text" class="form-control" placeholder="e.g., CSE, IT, ECE" required>
                                    <div class="form-text">Comma-separated list of allowed branches.</div>
                                </div>
                                <div class="col-md-6">
                                    <label class="form-label fw-semibold">Target Graduation Year <span
                                            class="text-danger">*</span></label>
                                    <select class="form-select" required>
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
                                        placeholder="e.g., 7.5" required>
                                </div>
                                <div class="col-md-6">
                                    <label class="form-label fw-semibold">Application Deadline <span
                                            class="text-danger">*</span></label>
                                    <input type="datetime-local" class="form-control" required>
                                </div>
                            </div>

                            <hr class="my-4">

                            <div class="d-flex justify-content-end gap-2">
                                <button type="button" class="btn btn-light border px-4">Cancel</button>
                                <button type="submit" class="btn btn-primary px-4">Submit for Approval</button>
                            </div>
                        </form>
                    </div>
                </div>
            </div>
        </div>
    </div>
</template>


