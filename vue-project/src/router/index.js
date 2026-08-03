import { createRouter, createWebHistory } from "vue-router"
import Home from '../components/home.vue'
import Login from "@/components/login.vue"
import Register from '@/components/register.vue'
import studentDash from "@/components/studentDash.vue"
import companyDash from "@/components/companyDash.vue"
import studentProfile from "@/components/studentProfile.vue"
import companyProfile from "@/components/companyProfile.vue"
import adminDash from "@/components/adminDash.vue"


const routes = [
    {
        path:'/',
        name:'home',
        component: Home
    },
    {
        path:'/login',
        name:'login',
        component: Login
    },
    {
        path:'/register',
        name:'register',
        component: Register
    },
    {
        path:'/student/dashboard',
        name:'student_dashboard',
        component: studentDash
    },
    {
        path:'/student/profile',
        name:'student_profile',
        component: studentProfile
    },
    {
        path:'/company/dashboard',
        name:'company_dashboard',
        component: companyDash
    },
    {
        path:'/company/profile',
        name:'company_profile',
        component: companyProfile
    },
    {
        path:'/admin/dashboard',
        name:'admin_dashboard',
        component: adminDash
    },
]

const router = createRouter({
    history:createWebHistory(),
    routes
})

export default router