# Nginx Reverse Proxy – Quick Reference

## 1. Purpose

Nginx acts as a web server and reverse proxy.

- Receives incoming HTTP/HTTPS requests.
- Forwards requests to backend applications.
- Can serve frontend static files (Angular, React, etc.).
- Handles HTTPS/TLS and request routing.

Example:

```text
Browser → Nginx (80/443) → Python Backend (8000)
```

## 2. Important Configuration Locations

Ubuntu/Debian:

```text
/etc/nginx/
├── nginx.conf
├── sites-available/
└── sites-enabled/
```

- `nginx.conf` – Main Nginx configuration.
- `sites-available/` – Website configuration files.
- `sites-enabled/` – Enabled website configurations.

## 3. Create a Website Configuration

```bash
sudo nano /etc/nginx/sites-available/my-python-app
```

Example configuration:

```nginx
server {
    listen 80;
    server_name api.company.com;

    location / {
        proxy_pass http://127.0.0.1:8000;

        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

**Important settings:**

| Setting | Purpose |
|---|---|
| `listen 80` | Nginx listens on HTTP port 80 |
| `server_name` | Domain name |
| `location /` | Matches incoming URL paths |
| `proxy_pass` | Backend application address |
| `proxy_set_header` | Passes request information to backend |

## 4. Enable the Configuration

```bash
sudo ln -s /etc/nginx/sites-available/my-python-app /etc/nginx/sites-enabled/
```

This enables the website configuration through a symbolic link.

## 5. Test and Reload Nginx

Check configuration syntax:

```bash
sudo nginx -t
```

If successful, reload Nginx:

```bash
sudo systemctl reload nginx
```

Check service status:

```bash
sudo systemctl status nginx
```

## 6. Troubleshooting Commands

| Command | Purpose |
|---|---|
| `sudo nginx -t` | Check configuration |
| `sudo systemctl status nginx` | Check Nginx status |
| `sudo systemctl restart nginx` | Restart Nginx |
| `sudo systemctl reload nginx` | Reload configuration |
| `sudo tail -f /var/log/nginx/error.log` | Monitor error logs |
| `sudo tail -f /var/log/nginx/access.log` | Monitor access logs |
| `sudo ss -ltnp` | Check listening ports |
| `curl -I http://localhost` | Test HTTP response |

## 7. Important Deployment Points

- Python backend must be running on the configured upstream port.
- The `proxy_pass` address must match the backend's actual listening address and port.
- DNS must point the domain to the correct server.
- Firewall rules must allow required traffic.
- HTTPS/TLS must be configured for secure public access.
- Test the configuration using `nginx -t` before reloading.
- Do not make production changes without authorization.

## Quick Workflow

Create configuration → Enable configuration → Test using `nginx -t` → Reload Nginx → Verify website → Check logs if errors occur.