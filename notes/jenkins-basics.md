## 1. Introduction to Jenkins

Jenkins is an automation tool used to automate software development tasks, especially Continuous Integration (CI) and Continuous Delivery/Deployment (CD).

It helps automate tasks such as:
- Building applications
- Running tests
- Deploying applications

## 2. Jenkins Architecture

### Jenkins Controller
- The main component of Jenkins.
- Manages jobs and pipelines.
- Assigns work to agents.

### Jenkins Agent
- A machine that performs the tasks assigned by the controller.

### Executor
- A slot that allows Jenkins to execute a build or task.

### Workspace
- A directory where Jenkins stores project files and performs build operations.

## 3. Freestyle Job

A Freestyle job is a basic type of Jenkins job that can be configured through the Jenkins dashboard.

### Practical Exercise

Created a Freestyle job named `jenkins-first-job`.

Added the following shell commands:

```bash
echo "Hello from Jenkins!"
whoami
date
```

### Result

- Build executed successfully.
- Jenkins printed the Hello World message.
- Identified the user executing the build (`jenkins`).
- Displayed the system date and time.
- Build status: SUCCESS.

## 4. Jenkins Dashboard Exploration

Explored:
- Jenkins Dashboard
- Manage Jenkins
- Nodes
- Built-In Node
- Build Executor Status
- Job configuration
- Console Output

## 5. Jenkins Home Directory

Jenkins stores its configuration, jobs, plugins and build information in its home directory.

Default location:

```text
/var/lib/jenkins
```

Explored the job directory and identified:
- `config.xml` – Job configuration.
- `builds/` – Build history and related information.
- `nextBuildNumber` – Next build number.

## 6. Topics Introduced but Not Yet Practised

- Pipeline jobs
- Jenkinsfile
- Groovy-based Pipeline syntax
- GitHub integration
- Build and test automation
- Docker integration
- CI/CD workflow

## 7. Next Learning Goals

1. Create a Pipeline job.
2. Understand Jenkinsfile syntax line by line.
3. Execute a Pipeline.
4. Connect Jenkins with GitHub.
5. Practise build and test automation.

**Learning status:** Jenkins fundamentals and first Freestyle job completed. Pipeline learning is next.