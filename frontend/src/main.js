import { createApp } from 'vue'
import App from './App.vue' 
import Navbar from './components/navbar.vue'
import Footer from './components/footer.vue'
import Home from './components/home.vue'
import Router from './router/index.js'


const app = createApp(App).use(Router)

app.component('Navbar', Navbar)
app.component('Footer', Footer)
app.component('Home', Home)

app.mount("#app")
