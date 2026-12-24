import {
    createRouter,
    createWebHistory
} from 'vue-router'

import {
    accessToken,
    currentUser
} from '../services/auth'

import HomeView from '../views/HomeView.vue'
import Login from '../views/Login.vue'
import Register from '../views/Register.vue'
import AdminDashboard from '../views/AdminDashboard.vue'
import ParticipantDashboard from '../views/ParticipantDashboard.vue'
import CourseList from '../views/CourseList.vue'



const routes = [
    {
        path: '/',
        name: 'home',
        component: HomeView
    },
     
    {
        path: '/login',
        name: 'login',
        component: Login
    },

    {
        path: '/register',
        name: 'register',
        component: Register
    },

    {
        path: '/admin/dashboard',
        name: 'admin-dashboard',
        component: AdminDashboard,
        meta : {
            requiresAuth: true,
            role: 'ADMIN'
        }
    },

    {
        path: '/participant/dashboard',
        name: 'participant-dashboard',
        component: ParticipantDashboard,
        meta: {
            requiresAuth: true,
            role: 'PARTICIPANT'
        }
    },

    {
        path: '/course',
        name: 'course',
        component: CourseList,
        meta: {
            requiresAuth: true
        }
    },

    // Redirects visitors to the homepage when they enter an undefined frontend route.
    {
        path: '/:pathMatch(.*)*',
        redirect: '/'
    }
]

const router = createRouter({
    history: createWebHistory(),
    routes: routes
})

//Executes before every route navigation.
router.beforeEach((to, from) => {
    
    // Checks whether the destination requires authentication.
    if (to.meta.requiresAuth) {
        //Checks whether the frontend has an active login session.
        if(!accessToken.value || !currentUser.value) {
            return { name: 'login' }
        }
    }

    // Checks whether the user has the required role.
    if  (
        to.meta.role && 
        currentUser.value?.role !== to.meta.role
    ) {
        return { name: 'home' }
    }

    return true 
})


export default router