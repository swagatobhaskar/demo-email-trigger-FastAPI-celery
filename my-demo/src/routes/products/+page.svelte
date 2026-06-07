<script lang="ts">
    import type { PageProps } from "../$types";

    // Destructure the data prop. The object returned from load is wrapped inside data,
    // and $props() returns the props object, not the array itself.
    let { data }: PageProps = $props();
</script>

<main>
    <h2>Random Products</h2>

    {#if !data.products}
        <div class="card error">
            <p>Error fetching random products!</p>
        </div>
    
    {:else}
        <ul>
            {#each data.products as product (product.uuid)}
                <div class="card success">
                    <p><strong>UUID:</strong>{product.uuid}</p>
                    <p><strong>Name:</strong>{product.name}</p>
                    <p><strong>Price:</strong>{product.price}</p>
                    <p><strong>Category:</strong>{product.category}</p>
                    <p><strong>In Stock:</strong>{product.in_stock ? 'Available' : 'Out of Stock'}</p>
                </div>
            {/each}
        </ul>
    {/if}
</main>

<style>
    h2 {
        color: dodgerblue;
    }
    .card {
        padding: 2rem;
        border-radius: 8px;
        border: 2px solid #ccc;
        max-width: 400px;
    }
    .success { border-color: #4caf50; background: #e8f5e9; }
    .error { border-color: #f44336; background: #ffebee; }
</style>