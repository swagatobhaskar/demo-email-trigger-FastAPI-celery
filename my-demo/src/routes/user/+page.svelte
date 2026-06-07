<script lang="ts">
    import type { PageProps } from "../$types";

    let { data }: PageProps = $props();
</script>

<main>
    <h2>Random User</h2>

    {#if data.error}
        <div class="card error">
            <p>Error fetching random user!</p>
        </div>
    
    {:else}
        <div class="card success">
            <p><strong>ID:</strong> {data.id}</p>
            <p><strong>Username:</strong> {data.username}</p>
            <p><strong>Email:</strong> {data.email}</p>
            <p><strong>Job:</strong> {data.job}</p>
            <p><strong>Address:</strong> {data.address}</p>
            <p><strong>Bio:</strong> {data.bio}</p>
        </div>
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