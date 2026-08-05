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
                component: studentDash
            },
            {
                path: 'profile',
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
                component: companyDash
            },
            {
                path: 'profile',
                component: companyProfile
            },
        ]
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