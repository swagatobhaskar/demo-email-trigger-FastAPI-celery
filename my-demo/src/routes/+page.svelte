<!-- <h1>Welcome to SvelteKit</h1>
<p>Visit <a href="https://svelte.dev/docs/kit">svelte.dev/docs/kit</a> to read the documentation</p> -->

<script lang="ts">
	import type { PageProps } from "./$types";

    let { data }: PageProps = $props();
    // const { healthData, err } = data;
</script>

<main>
    <h1 style="color: #4CAF50;">System Status</h1>

    {#if data.error}
        <div class="card error">
            <p><strong>Status:</strong>{data.status}</p>
        </div>
    {:else}
        <div class="card {data.status === 'online' ? 'success' : 'warning'}">
            <p><strong>Status:</strong> {data.status.toUpperCase()}</p>
            <p><strong>Server Time:</strong> {data.server_time}</p>
            <p><strong>API Version:</strong> {data.mock_version}</p>
        </div>
    {/if}
</main>

<style>
    .card {
        padding: 2rem;
        border-radius: 8px;
        border: 2px solid #ccc;
        max-width: 400px;
    }
    .success { border-color: #4caf50; background: #e8f5e9; }
    .error { border-color: #f44336; background: #ffebee; }
</style>