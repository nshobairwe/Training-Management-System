import { createApp } from "vue";

// Imports the root Vue component.
import App from './App.vue'

// Imports our router configuration.
import router from "./router";

// Loads Bootstrap styling globally.
import 'bootstrap/dist/css/bootstrap.min.css'

// Creates a Vue application instance.
const app = createApp(App)

// Registers Vue Router
app.use(router)

// Mounts the Vue application inside the element with ID app.
app.mount('#app')