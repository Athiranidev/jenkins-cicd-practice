# Manual Python Deployment and Rollback – Quick Reference

## 1. Deployment preparation

**Step 1: Get application code**

First deployment:

```bash
git clone <repository-url>
cd <project-directory>
```

Subsequent updates: inspect changes and pull the approved branch.

```bash
git status
git pull origin main
```

**Step 2: Check Python version**

```bash
python3 --version
```

Check the application's required version and install a compatible version if necessary.

**Step 3: Create and activate virtual environment**

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

**Step 4: Install dependencies**

```bash
pip install -r requirements.txt
```

**Step 5: Configure environment variables**

Configure the required production settings using an approved `.env` file or systemd environment file.

Never expose production passwords or API keys in GitHub.

## 2. Prepare separate release directories

For safer manual rollback, keep different application versions separately.

Example:

```text
/srv/my-python-app/
├── releases/
│   ├── release-1/
│   ├── release-2/
│   └── release-3/
└── current -> releases/release-3/
```

- `releases/` – Stores different application versions.
- `release-1/` – Previous working version.
- `release-2/` – Another release.
- `release-3/` – Current release.
- `current` – Symbolic link pointing to the active version.

Prepare and test a new release in its own directory. Do not overwrite the previous working release.

Each release should have its required dependencies and configuration references.

## 3. Start and verify the application

Example FastAPI startup command:

```bash
.venv/bin/uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Test the application:

```bash
curl -i http://127.0.0.1:8000/
```

The actual command and endpoint depend on the project.

## 4. Switch to the new release

After preparing the new release, update the active symbolic link:

```bash
sudo ln -sfnT /srv/my-python-app/releases/release-3 /srv/my-python-app/current
```

The systemd service should use `/srv/my-python-app/current` as its working directory and start the application from that release.

Restart the application:

```bash
sudo systemctl restart my-python-app
```

Verify:

```bash
sudo systemctl status my-python-app
```

Also check the HTTP response and application logs.

## 5. Manual rollback if deployment fails

Suppose release-3 fails and release-2 was the previous working version.

**Step 1: Check the failure**

```bash
sudo journalctl -u my-python-app -n 50 --no-pager
```

**Step 2: Switch back to the previous release**

```bash
sudo ln -sfnT /srv/my-python-app/releases/release-2 /srv/my-python-app/current
```

**Step 3: Restart the application**

```bash
sudo systemctl restart my-python-app
```

**Step 4: Verify recovery**

```bash
sudo systemctl status my-python-app
```

```bash
curl -i http://127.0.0.1:8000/
```

**Step 5: Inspect logs**

```bash
sudo journalctl -u my-python-app -f
```

Confirm that the previous version works correctly.

## 6. Important troubleshooting commands

| Purpose | Command |
|---|---|
| Check application status | `systemctl status my-python-app` |
| Check application logs | `journalctl -u my-python-app -n 50` |
| Monitor live logs | `journalctl -u my-python-app -f` |
| Check application port | `sudo ss -ltnp 'sport = :8000'` |
| Check Nginx status | `systemctl status nginx` |
| Check Nginx configuration | `sudo nginx -t` |
| Check Nginx error logs | `sudo tail -n 50 /var/log/nginx/error.log` |
| Check active release | `readlink -f /srv/my-python-app/current` |

## 7. Important deployment precautions

- Preserve the previous working release before deploying new code.
- Use separate virtual environments for separate releases when dependencies may change.
- Keep production environment files and secrets outside the Git repository.
- Check file permissions and service-user access.
- Verify the application after every deployment.
- Database migrations may require a separate backup and recovery procedure.
- Obtain authorization before production restarts, rollbacks or configuration changes.

## Remember the workflow

**Manual deployment:**

Get code → Prepare environment → Install dependencies → Configure variables → Start application → Test → Manage with systemd → Configure Nginx → Verify.

**Manual rollback:**

Identify failure → Check logs → Switch to previous release → Restart service → Verify recovery.

This process uses manually executed commands. A deployment script or CI/CD pipeline is not required.