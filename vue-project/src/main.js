import { createApp } from 'vue'
import App from './App.vue' 
import Navbar from './components/navbar.vue'
import Footer from './components/footer.vue'
import Home from './components/home.vue'


const app = createApp(App)

app.component('Navbar', Navbar)
app.component('Footer', Footer)
app.component('Home', Home)

app.mount("#app")
