# Jenkins and GitHub Integration

## 1. Objective
Integrate Jenkins with GitHub to automatically trigger pipeline builds whenever code changes are pushed to the repository.

## 2. Pipeline Configuration
- Created a Pipeline job in Jenkins.
- Selected Pipeline script from SCM.
- Selected Git as the source control management system.
- Configured the GitHub repository URL.
- Set the branch to `*/main`.
- Set the script path to `Jenkinsfile`.

## 3. GitHub Webhook Configuration
- Enabled GitHub hook trigger for GITScm polling in Jenkins.
- Created a webhook in the GitHub repository.
- Configured the webhook to send push events to Jenkins.
- Used Cloudflare Quick Tunnel to temporarily expose local Jenkins through HTTPS.

## 4. Webhook Testing
- Verified that GitHub could reach Jenkins.
- Webhook delivery returned HTTP 200.
- Confirmed successful communication between GitHub and Jenkins.

## 5. Automatic Build Testing
- Updated the README.md file in GitHub.
- Committed the change to the main branch.
- Jenkins automatically detected the push event.
- Jenkins started build #6 without manually clicking Build Now.
- Build completed successfully.

## 6. Cleanup
- Stopped the temporary Cloudflare Tunnel after testing.
- Confirmed that the GitHub repository was up to date.

## 7. What I Learned
- How Jenkins retrieves a Jenkinsfile from GitHub.
- How GitHub webhooks trigger Jenkins builds.
- How a temporary tunnel can expose a locally hosted Jenkins server.
- How to verify webhook deliveries and Jenkins build results.
- The difference between manually triggered and automatically triggered builds.