import type { PageLoad } from "./$types";

import type { Product } from "$lib/types/product";
// import { PUBLIC_API_URL } from "$env/dynamic/public";
import { env } from '$env/dynamic/public';

export const load: PageLoad = async ({ fetch }) => {
    try {
        const res = await fetch(`${env.PUBLIC_API_URL}/random-products`);
        
        if (!res.ok) {
            return { products: [], status: "offline", error: "Backend Unreachable!" };
        }
        const data: Product[] = await res.json();
        // console.log("DATA: ", data);
        return {
            products: data
        };
    }
    
    catch (err) {
            return { products: [], status: "offline", error: err };
    }
}