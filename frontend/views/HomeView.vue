<script setup>
import { ref } from 'vue'
import api from '../services/api'

const message = ref('')

// Declares an asynchronous function that can wait for an API response.
async function checkBackend() {
    message.value = 'Checking connection..'

    try{
        await api.get('auth/me') // Sends a GET request to Django's current user endpoint.

        message.value = 'Backend connected successfully'
    }catch (error) {
        if (error.reponse?.status === 401){
            message.value = 'Backend connected. Login required'
        }else{
            message.value = 'Backend connected failed'
        }
    }
}
</script>

<template>

<div class="container mt-5>
    <h1>Training Course Management System<h1>
    <p>Welcome to our training platform</p>

    <button
    class="btn btn-primary"
    @click="checkBackend"
    >
    Check Backend connection
    </button>

    <p v-if="message class="mt-3">
    {{ message }}
    </p>

    </div>

</template>