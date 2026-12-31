# DNS and HTTPS/TLS – Deployment Quick Reference

## Purpose

- DNS connects a domain name to the server's public IP address.
- TLS certificate establishes server identity and enables encrypted HTTPS communication.
- Nginx handles incoming HTTP/HTTPS requests.

## Prerequisites

- Linux server with a public IP address (preferably static).
- Domain name and access to its DNS management panel.
- Nginx installed and configured.
- Application deployed and accessible through its backend port.
- Permission to configure server firewall and cloud security rules.

## Step 1: Get the server's public IP

Obtain the public IP from the cloud provider or server administrator.

Do not use private LAN addresses such as `192.168.x.x` for a public DNS record.

## Step 2: Configure DNS records

Open the domain's DNS management panel.

Create an A record:

| Type | Name | Value |
|---|---|---|
| A | api | SERVER_PUBLIC_IP |

Example:

`api.company.com → 203.0.113.10`

If using IPv6, configure an AAAA record with the correct public IPv6 address.

Save the DNS record and allow time for propagation.

Verify:

```bash
dig +short A api.company.com
```

The result should show the correct public IP.

## Step 3: Allow incoming network traffic

Ensure the server firewall and cloud security group allow:

| Port | Purpose |
|---|---|
| TCP 80 | HTTP and common certificate validation |
| TCP 443 | HTTPS |

For Certbot's standard HTTP-01 validation, port 80 must be reachable from the internet.

## Step 4: Configure Nginx for HTTP

Create or update:

`/etc/nginx/sites-available/my-app`

Example:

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

Enable the configuration:

```bash
sudo ln -s /etc/nginx/sites-available/my-app /etc/nginx/sites-enabled/
```

Test and reload:

```bash
sudo nginx -t
sudo systemctl reload nginx
```

Verify that the HTTP website is accessible:

```bash
curl -I http://api.company.com
```

## Step 5: Install Certbot

Certbot helps obtain and install TLS certificates.

For Ubuntu, follow the official Certbot installation instructions for Nginx.

The recommended Snap installation commands are:

```bash
sudo snap install --classic certbot
sudo ln -s /snap/bin/certbot /usr/local/bin/certbot
```

Check installation:

```bash
certbot --version
```

Avoid mixing multiple Certbot installation methods.

## Step 6: Obtain and configure the TLS certificate

Back up the Nginx configuration before using Certbot to modify it.

Run:

```bash
sudo certbot --nginx -d api.company.com
```

Certbot will:

1. Ask for an email address and agreement to its terms.
2. Verify domain control.
3. Request the certificate from Let's Encrypt.
4. Configure Nginx to use the certificate.
5. Offer HTTPS redirection where supported.

After successful configuration, the website should support:

`https://api.company.com`

## Step 7: Verify HTTPS

Check Nginx configuration:

```bash
sudo nginx -t
```

Reload if needed:

```bash
sudo systemctl reload nginx
```

Test HTTPS:

```bash
curl -I https://api.company.com
```

Check certificate details:

```bash
sudo certbot certificates
```

Also open the HTTPS URL in a browser and verify the certificate.

## Step 8: Verify automatic renewal

Certificates expire and need renewal.

Test the renewal process:

```bash
sudo certbot renew --dry-run
```

Check the renewal timer if applicable:

```bash
systemctl list-timers | grep certbot
```

Confirm that automatic renewal is configured and working.

## Step 9: Troubleshooting

| Problem | What to check |
|---|---|
| Domain not resolving | DNS A/AAAA records |
| Website unreachable | Server IP, firewall, ports 80/443 |
| Certificate validation failed | DNS, port 80, Nginx configuration |
| HTTPS not working | Certificate installation, Nginx configuration |
| Backend 502 error | Python service, upstream address and port |
| Certificate renewal failed | Certbot logs, renewal configuration and validation |

Useful commands:

```bash
dig +short api.company.com
sudo nginx -t
sudo systemctl status nginx
sudo tail -n 50 /var/log/nginx/error.log
sudo certbot certificates
sudo certbot renew --dry-run
```

## Deployment Workflow – Remember

1. Obtain server public IP.
2. Configure DNS A/AAAA records.
3. Verify DNS resolution.
4. Allow required firewall traffic.
5. Configure Nginx HTTP server.
6. Test HTTP accessibility.
7. Install Certbot.
8. Obtain and install TLS certificate.
9. Verify HTTPS.
10. Test automatic certificate renewal.

**Important:** For wildcard certificates or servers where HTTP port 80 cannot be accessed publicly, DNS-01 validation may be used. It requires creating a DNS TXT record under `_acme-challenge` and proving domain control.

**Security:** Protect private keys, DNS API credentials and server configuration. Perform production changes only with authorization.