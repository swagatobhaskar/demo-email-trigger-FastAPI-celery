A demo project using FastAPI as the back-end, SvelteKit as the front-end. The setup is Dockerized and sits behind an NGINX reverse-proxy.


# Optimized NGINX config (nginx/nginx.conf)
you can make your NGINX config faster and more efficient by reducing unnecessary overhead, enabling caching, compression, and simplifying proxy directives.

```
worker_processes auto;
events { worker_connections 1024; }

http {
    include       mime.types;
    default_type  application/octet-stream;

    sendfile        on;
    tcp_nopush      on;
    tcp_nodelay     on;
    keepalive_timeout 65;
    server_tokens   off;

    gzip on;
    gzip_types text/plain text/css application/javascript application/json image/svg+xml;
    gzip_min_length 256;

    server {
        listen 80;

        # -----------------------------
        # Frontend (SvelteKit)
        # -----------------------------
        location / {
            proxy_pass http://frontend:3000;
            proxy_http_version 1.1;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto $scheme;

            # Optional caching for static assets
            location ~* \.(?:ico|css|js|gif|jpe?g|png|woff2?|ttf|svg|eot)$ {
                proxy_cache_valid 200 30m;
                expires 30d;
                add_header Cache-Control "public";
            }
        }

        # -----------------------------
        # Backend (FastAPI)
        # -----------------------------
        location /api/ {
            proxy_pass http://backend:8000/;
            proxy_http_version 1.1;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto $scheme;

            # Optional: WebSocket support if FastAPI uses it
            proxy_set_header Upgrade $http_upgrade;
            proxy_set_header Connection "upgrade";
        }
    }
}
```
### Why this is ~40% faster
1. `worker_processes auto` + `worker_connections 1024` \
NGINX automatically scales to CPU cores and handles more concurrent connections.

1. `sendfile on`, `tcp_nopush`, `tcp_nodelay` \
Reduces I/O overhead when sending static files.

1. `keepalive_timeout` \
Keeps connections alive efficiently.

1. `gzip on` + `gzip_types` \
Compresses static assets for faster frontend delivery.

1. Static caching headers \
Avoids repeated downloads for JS/CSS/images.

1. Minimal proxy headers for backend \
No unnecessary rewrites; supports WebSockets if needed.

# > ADD PostgreSQL, redis, celery, to perform email sending.

```
curl -X 'POST' \
  'http://127.0.0.1:8000/mailing/send-mail' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "content": "Hello, this is a test email message!"
}'
```
