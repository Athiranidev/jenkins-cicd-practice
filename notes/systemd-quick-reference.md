# systemd Service – Quick Reference

## 1. Purpose

systemd manages applications as Linux services.

It helps to:
- Run applications in the background.
- Start applications automatically after reboot.
- Restart applications after failures.
- Monitor service status and logs.

## 2. Create a service file

```bash
sudo nano /etc/systemd/system/my-python-app.service
```

### Basic service configuration

```ini
[Unit]
Description=My Python Application
After=network.target

[Service]
User=appuser
WorkingDirectory=/srv/my-python-app
ExecStart=/srv/my-python-app/.venv/bin/uvicorn app.main:app --host 127.0.0.1 --port 8000
Restart=on-failure
RestartSec=5

[Install]
WantedBy=multi-user.target
```

**Important fields:**

| Field | Purpose |
|---|---|
| `User` | Linux account running the application |
| `WorkingDirectory` | Project location |
| `ExecStart` | Application startup command |
| `Restart` | Restart behaviour after failure |
| `WantedBy` | Boot startup target |

Replace the example paths, username and startup command with the actual project details. The service account must exist and have the necessary permissions.

## 3. Manage the service

```bash
sudo systemctl daemon-reload
sudo systemctl start my-python-app
sudo systemctl enable my-python-app
```

Alternatively, start and enable together:

```bash
sudo systemctl enable --now my-python-app
```

## 4. Useful commands

| Command | Purpose |
|---|---|
| `systemctl status my-python-app` | Check status |
| `systemctl start my-python-app` | Start |
| `systemctl stop my-python-app` | Stop |
| `systemctl restart my-python-app` | Restart |
| `systemctl enable my-python-app` | Enable at boot |
| `systemctl disable my-python-app` | Disable at boot |
| `journalctl -u my-python-app -f` | View live logs |
| `journalctl -u my-python-app -n 50` | View last 50 log entries |

## 5. Remember

- `daemon-reload` — reload systemd service definitions after editing a service file.
- `restart` — restart the application.
- `enable` — configure automatic startup after reboot.
- `status` — check whether the service is running.

**Workflow:**

Create service file → daemon-reload → start → enable → check status → inspect logs.