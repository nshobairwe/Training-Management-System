import { ref } from 'vue'

export const accessToken = ref(null)

export const refreshToken = ref(null)

export const currentUser = ref(null)


export function setSession(data){
    accessToken.value = data.access
    refreshToken.value = data.refresh
    currentUser.value = data.user
}

export function clearSession() {
    accessToken.value = null
    refreshToken.value = null
    currentUser.value = null
}