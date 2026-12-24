<script setup>
import { computed } from 'vue'
import { currentUser } from '../services/auth'

const isLoggedIn = computed(() => {
    return currentUser.value !== null
})

const isAdmin = computed(() => {
    return currentUser.value?.role === 'ADMIN'
})

const isParticipant = computed(() => {
    return currentUser.value?.role === 'PARTICIPANT'
})
</script>

<template>
    <nav class="navbar navbar-dark bg-dark">

        <div class="continer d-flex flex-wrap">

            <RouterLink
                class="navbar-brand"
                to="/"
                >
                TCMS
                </RouterLink>

                <div class="d-flex flex-warp gap-3">

                    <RouterLink 
                        class="text-white text-decoration-none"
                        to="/"
                        >
                        Home
                        </RouterLink>

                        <RouterLink
                            v-if="!isLoggedIn"
                            class="text-white text-decoration-none"
                            to="/login"
                            >
                            Login
                        </RouterLink>

                        <RouterLink
                            v-if="!isLoggedIn"
                            class="text-white text-decoration-none"
                            to="/register"
                            >
                            Register
                            </RouterLink>

                        <RouterLink
                            v-if="isAdmin"
                            class="text-white text-decoration-none"
                            to="/admin/Dashboard"
                            >
                            Admin Dashboard
                            </RouterLink>

                        <RouterLink
                            v-if="isParticipant"
                            class="text-white text-decoration-none"
                            to="/participant/dashboard"
                            >
                            My Dashboard
                            </RouterLink>

                            <RouterLink
                                v-if="isLoggedIn"
                                class="text-white text-decoration-none"
                                to="/course"
                                >
                                Course
                            </RouterLink>
                        </div>

                        </div>

</template>