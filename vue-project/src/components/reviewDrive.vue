<template>
    <div class="container my-4" id="review-applicants-view">
        <div class="d-flex justify-content-between align-items-center mb-4">
            <div>
                <h2 class="h3 mb-1 text-gray-800 fw-bold">Manage Applicants</h2>
                <nav aria-label="breadcrumb">
                    <ol class="breadcrumb mb-0">
                        <li class="breadcrumb-item"><a href="#" class="text-decoration-none">Dashboard</a></li>
                        <li class="breadcrumb-item"><a href="#" class="text-decoration-none">Drives</a></li>
                        <li class="breadcrumb-item active" aria-current="page">Software Development Engineer</li>
                    </ol>
                </nav>
            </div>
            <button class="btn btn-outline-secondary shadow-sm">
                ← Back
            </button>
        </div>
        <div class="card shadow-sm border-0 mb-4 drive-summary-card">
            <div class="card-body p-4">
                <div class="row align-items-center">
                    <div class="col-md-8">
                        <h4 class="fw-bold mb-2">Software Development Engineer</h4>
                        <div class="d-flex flex-wrap gap-3 text-muted small mb-2">
                            <span><span class="fw-semibold text-dark">ID:</span> DRV-2026-001</span>
                            <span class="opacity-25">|</span>
                            <span><span class="fw-semibold text-dark">Type:</span> Full-Time</span>
                            <span class="opacity-25">|</span>
                            <span><span class="fw-semibold text-dark">CTC:</span> 12.5 LPA</span>
                            <span class="opacity-25">|</span>
                            <span><span class="fw-semibold text-dark">Location:</span> Bangalore, Gurugram</span>
                        </div>
                        <div class="d-flex flex-wrap gap-3 text-muted small mb-0">
                            <span><span class="fw-semibold text-dark">Branches:</span> CSE, IT</span>
                            <span class="opacity-25">|</span>
                            <span><span class="fw-semibold text-dark">Min CGPA:</span> 7.5</span>
                            <span class="opacity-25">|</span>
                            <span><span class="fw-semibold text-dark">Deadline:</span> 15 Sep 2026</span>
                        </div>
                    </div>
                    <div class="col-md-4 text-md-end mt-3 mt-md-0">
                        <div class="d-inline-block text-center me-3">
                            <h4 class="fw-bold text-primary mb-0">145</h4>
                            <small class="text-muted">Total Applied</small>
                        </div>
                        <div class="d-inline-block text-center">
                            <h4 class="fw-bold text-warning mb-0">12</h4>
                            <small class="text-muted">Shortlisted</small>
                        </div>
                    </div>
                </div>
            </div>
        </div>
        <div class="card shadow-sm border-0">
            <div class="card-header bg-white border-bottom py-3 d-flex justify-content-between align-items-center">
                <h5 class="mb-0 fw-bold">Student Applications</h5>
                <div class="d-flex gap-2">
                    <input type="text" class="form-control form-control-sm" placeholder="Search name..."
                        style="width: 200px;">
                    <select class="form-select form-select-sm" style="width: 150px;">
                        <option value="all">All Statuses</option>
                        <option value="applied">Applied</option>
                        <option value="shortlisted">Shortlisted</option>
                        <option value="selected">Selected</option>
                        <option value="rejected">Rejected</option>
                    </select>
                    <button class="btn btn-sm btn-outline-dark">Export CSV</button>
                </div>
            </div>

            <div class="card-body p-0">
                <div class="table-responsive">
                    <table class="table table-hover align-middle mb-0">
                        <thead class="table-light">
                            <tr>
                                <th scope="col" class="ps-4">Candidate Name</th>
                                <th scope="col">Branch & Batch</th>
                                <th scope="col">CGPA</th>
                                <th scope="col">Resume</th>
                                <th scope="col">Current Status</th>
                                <th scope="col" class="text-end pe-4">Update Status</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr>
                                <td class="ps-4">
                                    <div class="d-flex align-items-center">
                                        <div class="applicant-avatar me-3">AK</div>
                                        <div>
                                            <div class="fw-bold">Amit Kumar</div>
                                            <div class="text-muted small">amit.k@institute.edu</div>
                                        </div>
                                    </div>
                                </td>
                                <td>CSE - 2026</td>
                                <td class="fw-medium text-dark">8.2</td>
                                <td><a href="#" class="btn btn-sm btn-light border text-primary">📄 View</a></td>
                                <td><span class="badge rounded-pill bg-secondary">Applied</span></td>
                                <td class="text-end pe-4">
                                    <div class="btn-group btn-group-sm">
                                        <button class="btn btn-outline-success">Shortlist</button>
                                        <button class="btn btn-outline-danger">Reject</button>
                                    </div>
                                </td>
                            </tr>
                            <tr>
                                <td class="ps-4">
                                    <div class="d-flex align-items-center">
                                        <div class="applicant-avatar me-3 bg-warning text-dark">SM</div>
                                        <div>
                                            <div class="fw-bold">Sneha Mishra</div>
                                            <div class="text-muted small">sneha.m@institute.edu</div>
                                        </div>
                                    </div>
                                </td>
                                <td>IT - 2026</td>
                                <td class="fw-medium text-dark">9.1</td>
                                <td><a href="#" class="btn btn-sm btn-light border text-primary">📄 View</a></td>
                                <td><span class="badge rounded-pill bg-warning text-dark">Shortlisted</span></td>
                                <td class="text-end pe-4">
                                    <div class="btn-group btn-group-sm">
                                        <button class="btn btn-success">Select</button>
                                        <button class="btn btn-outline-danger">Reject</button>
                                    </div>
                                </td>
                            </tr>
                            <tr>
                                <td class="ps-4">
                                    <div class="d-flex align-items-center">
                                        <div class="applicant-avatar me-3 bg-success text-white">RS</div>
                                        <div>
                                            <div class="fw-bold">Rahul Sharma</div>
                                            <div class="text-muted small">rahul.s@institute.edu</div>
                                        </div>
                                    </div>
                                </td>
                                <td>CSE - 2026</td>
                                <td class="fw-medium text-dark">8.8</td>
                                <td><a href="#" class="btn btn-sm btn-light border text-primary">📄 View</a></td>
                                <td><span class="badge rounded-pill bg-success">Selected</span></td>
                                <td class="text-end pe-4">
                                    <span class="text-success small fw-bold me-2">✓ Finalized</span>
                                </td>
                            </tr>
                            <tr>
                                <td class="ps-4">
                                    <div class="d-flex align-items-center">
                                        <div class="applicant-avatar me-3 bg-light text-muted">PJ</div>
                                        <div>
                                            <div class="fw-bold text-muted">Priya Jain</div>
                                            <div class="text-muted small">priya.j@institute.edu</div>
                                        </div>
                                    </div>
                                </td>
                                <td class="text-muted">ECE - 2026</td>
                                <td class="fw-medium text-muted">7.1</td>
                                <td><a href="#" class="btn btn-sm btn-light border text-muted disabled">📄 View</a></td>
                                <td><span class="badge rounded-pill bg-danger">Rejected</span></td>
                                <td class="text-end pe-4">
                                    <span class="text-danger small fw-bold me-2">✗ Dropped</span>
                                </td>
                            </tr>
                        </tbody>
                    </table>
                </div>
                <div class="d-flex justify-content-between align-items-center p-3 border-top bg-light">
                    <span class="small text-muted">Showing 1 to 4 of 145 entries</span>
                    <nav>
                        <ul class="pagination pagination-sm mb-0">
                            <li class="page-item disabled"><a class="page-link" href="#">Previous</a></li>
                            <li class="page-item active"><a class="page-link" href="#">1</a></li>
                            <li class="page-item"><a class="page-link" href="#">2</a></li>
                            <li class="page-item"><a class="page-link" href="#">3</a></li>
                            <li class="page-item"><a class="page-link" href="#">Next</a></li>
                        </ul>
                    </nav>
                </div>
            </div>
        </div>
    </div>
</template>


<style scoped>
.form-control:focus,
.form-select:focus {
    border-color: #0d6efd;
    box-shadow: 0 0 0 0.25rem rgba(13, 110, 253, 0.15);
}

.applicant-avatar {
    width: 40px;
    height: 40px;
    background-color: #e3f2fd;
    color: #0d6efd;
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: bold;
    border-radius: 50%;
}

.drive-summary-card {
    background: linear-gradient(135deg, #f8f9fc 0%, #eef2f7 100%);
    border-left: 4px solid #0d6efd;
}
</style>