import { createRouter, createWebHistory } from "vue-router"
import { isLoggedIn, role, authChecked, checkLogin } from "../auth";
import Home from '../components/home.vue'
import Login from "@/components/login.vue"
import Register from '@/components/register.vue'
import studentDash from "@/components/studentDash.vue"
import companyDash from "@/components/companyDash.vue"
import studentProfile from "@/components/studentProfile.vue"
import companyProfile from "@/components/companyProfile.vue"
import adminDash from "@/components/adminDash.vue"
import CreateDrive from "@/components/createDrive.vue";
import ReviewDrive from "@/components/reviewDrive.vue";
import AdmMgStud from "@/components/admMgStud.vue";
import AdmMgComp from "@/components/admMgComp.vue";
import AdmMgDrives from "@/components/admMgDrives.vue";
import AdmMgAps from "@/components/admMgAps.vue";
import reportList from "@/components/reportList.vue";
import viewReport from "@/components/viewReport.vue";
import { patchProp } from "vue";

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
        path:'/student',
        meta: {
            requiresAuth: true,
            role: 'student'
        },
        children:[
            {
                path: 'dashboard',
                name: 'student_dashboard',
                component: studentDash
            },
            {
                path: 'profile',
                name: 'student_profile',
                component: studentProfile
            }
        ]
    },
    {
        path:'/company',
        meta: {
            requiresAuth: true,
            role: 'company'
        },
        children: [
            {
                path: 'dashboard',
                name: 'company_dashboard',
                component: companyDash
            },
            {
                path: 'profile',
                name: 'company_profile',
                component: companyProfile
            },
            {
                path: 'create-drive',
                name: 'company_create_drive',
                component: CreateDrive
            }, 
            {
                path: 'review-drive/:id',
                name: 'company_review_drive',
                component: ReviewDrive, 
                props: true
            }
        ]
    },
    {
        path:'/admin',
        meta: {
            requiresAuth: true,
            role: 'admin'
        },
        children: [
            {
                path: 'dashboard',
                name:'admin_dashboard',
                component: adminDash
            },
            {
                path: 'students',
                name: 'admin_students',
                component: AdmMgStud
            },
            {
                path: 'companies',
                name: 'admin_companies',
                component: AdmMgComp
            },
            {
                path: 'drives',
                name: 'admin_drives',
                component: AdmMgDrives
            },
            {
                path: 'applications',
                name: 'admin_applications',
                component: AdmMgAps
            },
            {
                path: 'reports',
                name: 'admin_reports',
                component: reportList
            },
            {
                path: 'reports/:id',
                name: 'admin_report_detail',
                component: viewReport
            }
        ]
    },
]

const router = createRouter({
    history:createWebHistory(),
    routes
})

router.beforeEach(async (to) => {
    if (!authChecked.value) {
        await checkLogin()
    }
    const requiresAuth = to.matched.some(
        route => route.meta.requiresAuth
    )
    const requiredRole = to.matched.find(
        route => route.meta.role
    )?.meta.role
    if (requiresAuth && !isLoggedIn.value) {
        return "/login"
    }

    if (requiredRole && requiredRole !== role.value) {
        return `/${role.value}/dashboard`
    }
})

export default router