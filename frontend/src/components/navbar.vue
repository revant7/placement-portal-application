<template>
  <nav class="navbar navbar-expand-lg navbar-light bg-light shadow-sm">
    <div class="container">
      <a class="navbar-brand fw-bold" href="#">PlacementPortal</a>
      <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarNav"
        aria-controls="navbarNav" aria-expanded="false" aria-label="Toggle navigation">
        <span class="navbar-toggler-icon"></span>
      </button>

      <div class="collapse navbar-collapse" id="navbarNav">
        <ul class="navbar-nav ms-auto">
          <li class="nav-item"><router-link class="nav-link" to="/">Home</router-link></li>
          <li class="nav-item"><a class="nav-link" href="#">Features</a></li>
          <li class="nav-item"><a class="nav-link" href="#">About</a></li>
          <li class="nav-item"><a class="nav-link" href="#">Contact</a></li>
          <li class="nav-item" v-if="!isLoggedIn"><router-link class="btn btn-primary ms-2"
              to="/login">Login</router-link></li>
          <li class="nav-item" v-if="!isLoggedIn"><router-link class="btn btn-success ms-2"
              to="/register">Register</router-link></li>
          <li class="nav-item" v-if="isLoggedIn && role"><router-link class="btn btn-success ms-2"
              :to="`/${role}/dashboard`">Dashboard</router-link></li>
          <li class="nav-item" v-if="isLoggedIn && role">
            <router-link :to="`/${role}/profile`" class="btn btn-outline-primary d-flex align-items-center mx-2">
              <i class="bi bi-person-circle me-2"></i> Profile
            </router-link>
          </li>
          <li class="nav-item" v-if="isLoggedIn"><button class="btn btn-danger ms-2" v-on:click="logout">Logout</button>
          </li>
        </ul>
      </div>
    </div>
  </nav>
</template>

<script setup>
import { isLoggedIn, role } from "../auth";
import { useRouter } from "vue-router";
import { api } from '@/auth';

const router = useRouter()

async function logout() {
  await fetch(api + "/logout", {
    method: "POST",
    credentials: "include"
  })
  isLoggedIn.value = false;
  role.value = null;
  router.push("/login");

}

</script>
