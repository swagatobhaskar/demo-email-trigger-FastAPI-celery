import type { PageLoad } from "../$types";
import type { User } from "$lib/types/user";
// import { PUBLIC_API_URL } from '$env/dynamic/public';
import { env } from '$env/dynamic/public';

export const load: PageLoad = async ({ fetch }) => {
    try {
        console.log("User API URL: ", env.PUBLIC_API_URL);
        const res = await fetch(`${env.PUBLIC_API_URL}/users/`);

        if (!res.ok) {
            return { users: [], status: "offline", error: "Backend Unreachable!" };
        }
        const data: User[] = await res.json();
        console.log("Users DATA: ", data);
        return {
            users: data
        }
    }
    
    catch (err) {
            return { users: [], status: "offline", error: err };
    }
}