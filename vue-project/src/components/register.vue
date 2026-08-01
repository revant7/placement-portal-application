<template>
    <div class="container d-flex justify-content-center align-items-center vh-100">
        <div class="card shadow p-4" style="width: 400px;">
            <h3 class="text-center mb-3">Register</h3>
            <form>
                <div class="mb-3">
                    <label class="form-label">Username</label>
                    <input type="text" class="form-control" placeholder="Choose a username">
                </div>
                <div class="mb-3">
                    <label class="form-label">Password</label>
                    <input type="password" class="form-control" placeholder="Create a password">
                </div>
                <div class="mb-3">
                    <label class="form-label">Email</label>
                    <input type="email" class="form-control" placeholder="Enter email">
                </div>
                <div class="mb-3">
                    <select class="form-select">
                        <option selected>Select Role</option>
                        <option value="company">Company</option>
                        <option value="student">Student</option>
                        <!-- Admin is pre-existing, so not listed here -->
                    </select>
                </div>
                <button class="btn btn-success w-100">Register</button>
            </form>
            <div class="text-center mt-3">
                <small>Already have an account? <a href="login.html">Login</a></small>
            </div>
        </div>
    </div>
</template>