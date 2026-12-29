# Manual Application Deployment and Troubleshooting
## Learning Notes – Linux Fundamentals (Part 1)

**Status:** In Progress  
**Covered through:** Linux log inspection fundamentals

---

## 1. Website Architecture and HTTP Basics

### 1.1 Basic website request flow

When a user opens a website, the request generally follows this flow:

1. Browser sends a request.
2. DNS resolves the domain name to an IP address.
3. The request reaches the server.
4. Nginx or Apache receives the request.
5. The web server forwards it to the backend application when required.
6. The backend processes the request and may communicate with a database.
7. The response returns to the browser.

**Basic architecture:**

Browser → DNS → Server → Nginx/Apache → Backend Application → Database

### 1.2 Web server and reverse proxy

- Nginx and Apache are web servers.
- They can serve static files and forward requests to backend applications.
- A reverse proxy receives client requests and forwards them to the appropriate backend service.

### 1.3 HTTP 502 – Bad Gateway

HTTP 502 occurs when a gateway or reverse proxy receives an invalid response from an upstream server.

Example:

- Nginx is running.
- Python backend application is stopped.
- Nginx cannot connect to the backend.
- The website may return HTTP 502.

Other possible causes:
- Incorrect upstream IP or port.
- Backend connection refused.
- Upstream timeout.
- Incorrect proxy configuration.

---

## 2. Linux Distribution Identification

Before executing installation or configuration commands on a server, identify its Linux distribution.

### 2.1 Check hostname and system information

```bash
hostnamectl
```

Displays:
- Hostname.
- Operating system.
- Kernel version.
- Hardware architecture.
- Machine information.

### 2.2 Identify the Linux distribution

```bash
cat /etc/os-release
```

Important fields:

| Field | Meaning |
|---|---|
| ID | Actual Linux distribution |
| ID_LIKE | Related distribution family |
| VERSION_ID | Distribution version |
| PRETTY_NAME | Human-readable OS name |

Example:

```text
ID=ubuntu
ID_LIKE=debian
```

This means Ubuntu is the installed distribution and Debian is its related distribution family.

Another example:

```text
ID=fedora
ID_LIKE="rhel centos"
```

This means Fedora is the actual distribution, related to the RHEL/CentOS family.

**Important:** ID identifies the actual OS. ID_LIKE indicates related distributions and compatibility.

### 2.3 Linux distributions and package managers

| Distribution | Package manager |
|---|---|
| Ubuntu | APT |
| Debian | APT |
| Fedora | DNF |
| RHEL | DNF / YUM on older systems |
| Rocky Linux | DNF |
| AlmaLinux | DNF |
| openSUSE | Zypper |
| Arch Linux | Pacman |

Check available package managers:

```bash
command -v apt dnf yum zypper pacman
```

Always identify the distribution and package manager before installing software.

---

## 3. SSH – Secure Shell

SSH is a protocol used to securely connect to and manage remote computers.

### 3.1 Password authentication

Example:

```bash
ssh username@server-ip
```

Example:

```bash
ssh developer@192.168.1.100
```

The server may request the account password if password authentication is enabled.

### 3.2 Private-key authentication

Example:

```bash
ssh -i /path/to/private-key.pem username@server-ip
```

Example:

```bash
ssh -i ~/Downloads/company-server.pem developer@192.168.1.100
```

Restrict private-key permissions:

```bash
chmod 400 ~/Downloads/company-server.pem
```

A private key must be kept secure and never shared.

### 3.3 SSH key authentication concepts

- Private key: Remains with the client.
- Public key: Installed on the server.
- The server verifies the client using the corresponding public key.

### 3.4 Authentication vs Authorization

| Authentication | Authorization |
|---|---|
| Verifies identity | Determines permitted actions |
| Who are you? | What can you do? |
| Example: SSH login | Example: Permission to restart Nginx |

**Important:** Successfully logging into a server does not mean permission to modify every service or configuration.

---

## 4. Linux Directory Structure

Linux uses a hierarchical filesystem structure starting from the root directory `/`.

Inspect the root directory:

```bash
ls -l /
```

Important directories:

| Directory | Purpose |
|---|---|
| `/` | Root of the filesystem |
| `/etc` | System configuration files |
| `/var` | Variable data |
| `/var/log` | System and application logs |
| `/var/lib` | Persistent application and service data |
| `/var/cache` | Cached data |
| `/home` | Regular users' home directories |
| `/root` | Root user's home directory |
| `/usr/bin` | Executable programs |
| `/tmp` | Temporary files |
| `/opt` | Optional third-party software |
| `/srv` | Data served by system services |
| `/boot` | Boot-related files |
| `/dev` | Device files |
| `/proc` | Process and kernel information |
| `/sys` | Kernel and device information |

### 4.1 Symbolic links

A symbolic link is a reference to another file or directory, similar to a shortcut.

Example:

```text
/bin -> usr/bin
```

Inspect a symbolic link:

```bash
ls -ld /bin
```

Other examples observed on Ubuntu:

```text
/lib -> usr/lib
/lib64 -> usr/lib64
/sbin -> usr/sbin
/var/lock -> /run/lock
/var/run -> /run
```

---

## 5. Linux File Permissions

Inspect files and directories:

```bash
ls -l
```

Inspect a directory entry itself:

```bash
ls -ld /var/log
```

### 5.1 Understanding file types

The first character of the permission string indicates the file type.

| Character | Meaning |
|---|---|
| `d` | Directory |
| `-` | Regular file |
| `l` | Symbolic link |
| `c` | Character device |
| `b` | Block device |
| `p` | Named pipe |
| `s` | Socket |

### 5.2 Understanding permissions

Example:

```text
-rw-r--r--
```

The permission groups are:

| Group | Permissions |
|---|---|
| Owner | `rw-` |
| Group | `r--` |
| Others | `r--` |

Permission meanings:

- `r` = Read
- `w` = Write
- `x` = Execute

For directories:
- Read: List directory contents.
- Write: Create, delete or rename directory entries, subject to other permissions.
- Execute: Enter or traverse the directory.

### 5.3 Understanding ownership

Example:

```text
-rw-r--r-- 1 athirani developers 2048 Dec 29 10:30 app.py
```

| Field | Meaning |
|---|---|
| `-rw-r--r--` | File type and permissions |
| `1` | Hard-link count |
| `athirani` | Owner |
| `developers` | Group |
| `2048` | File size in bytes |
| `Dec 29 10:30` | Modification time |
| `app.py` | Filename |

### 5.4 Special permissions

- Setgid (`s`): On directories, newly created files and subdirectories generally inherit the directory's group.
- Sticky bit (`t`): In shared directories, users generally cannot delete or rename entries owned by other users.

Example:

```text
drwxrwxrwt
```

The sticky bit is commonly used on `/tmp`.

### 5.5 Deployment relevance

When an application fails with a permission error, investigate:
- File ownership.
- Group ownership.
- Read/write/execute permissions.
- Whether the application service account can access the required files.

---

## 6. Linux Logs and Log Inspection

Logs record events generated by the operating system, applications and services.

The main log directory is:

```bash
/var/log
```

Inspect its contents:

```bash
ls -l /var/log
```

### 6.1 Important Linux log files

| Log file | Purpose |
|---|---|
| `/var/log/syslog` | General system messages |
| `/var/log/auth.log` | Authentication and authorization events |
| `/var/log/kern.log` | Kernel messages |
| `/var/log/boot.log` | Boot-related messages |
| `/var/log/dpkg.log` | Package management activity |
| `/var/log/dmesg` | Captured kernel messages |
| `/var/log/wtmp` | Login/logout records |
| `/var/log/btmp` | Failed login records |

Note: `wtmp` and `btmp` are binary records, not ordinary text logs. Use `last` and `lastb` to inspect them.

### 6.2 Application-specific logs

Services can maintain their own log directories.

Example:

```text
/var/log/jenkins
```

Inspect:

```bash
ls -lah /var/log/jenkins
```

Systemd-managed services may also write logs to the systemd journal.

### 6.3 Commands for reading logs

**cat – Display file contents**

```bash
cat app.log
```

**less – View large files with scrolling and searching**

```bash
less app.log
```

Useful controls:
- Arrow keys: Scroll.
- `/ERROR`: Search.
- `n`: Next match.
- `q`: Exit.

**tail – Display the last lines**

```bash
tail app.log
```

Displays the last 10 lines by default.

Display the last 30 lines:

```bash
tail -n 30 app.log
```

**tail -f – Follow new log entries**

```bash
tail -f app.log
```

Continuously displays new entries as they are written.

Press `Ctrl + C` to stop.

**grep – Search for text**

```bash
grep "ERROR" app.log
```

Case-insensitive search:

```bash
grep -i "error" app.log
```

Show matching line numbers:

```bash
grep -in "error" app.log
```

### 6.4 Combining commands using pipes

A pipe (`|`) sends the output of one command to another command.

Example:

```bash
tail -n 100 app.log | grep -i "error"
```

Explanation:
1. Read the last 100 lines.
2. Pass those lines to `grep`.
3. Display only lines containing `error`, regardless of case.

### 6.5 Troubleshooting examples

| Problem | Where to investigate |
|---|---|
| SSH login failure | `/var/log/auth.log` |
| Nginx 502 error | Nginx error log |
| Jenkins service failure | Jenkins logs / systemd journal |
| Package installation failure | `/var/log/dpkg.log` |
| Kernel or hardware issue | `/var/log/kern.log` |

---

## 7. Practical Commands Covered

```bash
# System identification
hostnamectl
cat /etc/os-release

# Package manager identification
command -v apt dnf yum zypper pacman

# SSH connection
ssh username@server-ip
ssh -i /path/to/key.pem username@server-ip

# Root directory inspection
ls -l /
ls -ld /bin

# Directory inspection
ls -l /var
ls -l /var/log

# Log directory inspection
ls -lah /var/log/jenkins

# Log reading
cat app.log
less app.log
tail app.log
tail -n 30 app.log
tail -f app.log

# Log searching
grep "ERROR" app.log
grep -i "error" app.log
grep -in "error" app.log

# Combined log inspection
tail -n 100 app.log | grep -i "error"
```

---


