import axios  from "axios";
import { accessToken } from "./auth";

const api = axios.create({
    baseURL: import.meta.env.VITE_API_URL, // Creates a configured Axios instance with a reusable base URL.

    headers: {
        'Content-Type': 'application/json' // Indicates the format of JSON request bodies sent to the Django REST API.
    },
    timeout: 10000 // Specifies a request timeout of 10,000 milliseconds, or 10 seconds.
})

// An interceptor executes before Axios sends a request.
api.interceptors.request.use((config) => {

    // Checks whether an access token is available.
    if(accessToken.value) {
        //Automatically attaches the JWT token to the request.
        config.headers.Authorization =   `Bearer ${accessToken.value}`
    }
    // Returns the configured request so Axios can continue.
    return config
})

export default api