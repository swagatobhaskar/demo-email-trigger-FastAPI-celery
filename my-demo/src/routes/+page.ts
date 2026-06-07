import { error } from '@sveltejs/kit';
import type { PageLoad } from './$types';
// import { PUBLIC_API_URL } from '$env/static/public';
import { env } from '$env/dynamic/public';

export const load: PageLoad = async ({ fetch }) => {
    try {
        const resp = await fetch(`${env.PUBLIC_API_URL}/health`);

        if (!resp.ok) {
            return { status: "offline", error: "Backend Unreachable!" };
        }

        const data = await resp.json();
        // console.log("DATA: ", data);
        return data;
    } catch (err) {
        console.log("ERROR: ", err);
        return { status: "offline", error: err };
    }
}