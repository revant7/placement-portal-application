import { ref } from "vue";

export const isLoggedIn = ref(false);
export const currentUser = ref(null);
export const role = ref(null);
export const authChecked = ref(false);

export const api = "http://localhost:5000";

export async function checkLogin() {
    try {
        const response = await fetch(api + "/check-login", {
            credentials: "include"
        });

        if (response.ok) {
            const data = await response.json();
            isLoggedIn.value = true;
            role.value = data.role;
        } else {
            isLoggedIn.value = false;
            role.value = null;
        }
    } catch (error) {
        isLoggedIn.value = false;
        role.value = null;
    }
    authChecked.value = true;
}