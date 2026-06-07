<script lang="ts">
    import type {PageProps} from '../$types';
    const { data }: PageProps = $props();

    import { env } from '$env/dynamic/public';
    let message = $state('');
    let status = $state('');

    async function submitForm(event: SubmitEvent) {
        event.preventDefault();
        status = 'Sending ...';
        
        const res = await fetch(`${env.PUBLIC_API_URL}/mailing/send-email`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ 'content': message })
        });

        status = res.ok ? "Message sent!" : "Error sending message";
    }
</script>

<!-- Page to send email to a list of users -->

<div>
    <section>
        <h3>Registered Users</h3>
        {#if data.users.length === 0}
            <p>No users found.</p>
        {/if}
        <ul>
            {#each data.users as user (user.id)}
                <p>User id: {user.id}</p>    
                <p>User name: {user.name}</p>
                <p>User Email: {user.email}</p>
            {/each}
        </ul>
    </section>

    <form onsubmit={submitForm}>
        <textarea
            bind:value={message}
            name="message"
            rows="6"
            placeholder="A message for users..."
        >
        </textarea>
        <button type='submit'>Send</button>
    </form>

    <p>{status}</p>
</div>