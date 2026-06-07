import type { PageLoad } from "./$types";

// import { PUBLIC_API_URL } from '$env/dynamic/public';
import { env } from '$env/dynamic/public';

export const load: PageLoad = async ({ fetch }) => {
    try {
        const res = await fetch(`${env.PUBLIC_API_URL}/random-user`);

        if (!res.ok) {
            return { status: "offline", error: "Backend Unreachable!" };
        }
        const data = await res.json();
        // console.log("DATA: ", data);
        return data;
    }
    
    catch (err) {
            return { status: "offline", error: err };
    }
}