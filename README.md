# Multi-Tier Application Deployment using Ansible (Learning Project)

## 1. Project Introduction

This project is a *hands-on learning project* created to understand how a *real-world multi-tier application* is deployed and automated using *Ansible*.

This was my *first experience* working with:
- Backend services
- APIs
- systemd services
- Reverse proxy
- Ansible roles and templates
- Git and GitHub

The goal of this project was *not just to make it work, but to understand **why each component exists and how they communicate*.

This Project is not about creating iconic websites that access high level security backend serversthis is all about the solution of work system of a real life senerio that is so messy and time consuming on-premise servers manual configuration exchange with one simple tool
---

## 2. Environment Details

I use 3 RHEL 9.7 machines because i create this project on my laptop with limited resources so if you want to increase the number of servers then you can!!!

- OS: Red Hat Enterprise Linux 9.7
- Ansible Core: 2.14.18
- Number of VMs: 3
  - 1 Control Node (Ansible)
  - 1 Frontend Node (RHEL 9.7)
  - 1 Backend Node (RHEL 9.7)
- Internet access: Enabled (I Used Public IP addresses here)
- User: ansible (with sudo privileges)

---

## 3. Architecture Overview

This project follows a *two-tier application model*:

Client (Browser or curl)
        |
        v
Frontend Server (Apache HTTPD)
        |
        v
Backend Server (Python Flask API on port 5000)

The frontend server does *not directly expose the backend*.  
Instead, Apache works as a *reverse proxy*, forwarding /api requests to the backend.

---

## 4. Why This Architecture Is Used

- Separates frontend and backend responsibilities
- Backend is protected from direct public access
- Easier to scale and manage
- Commonly used in real production environments
- Helps understand how APIs work internally

---

## 5. Project Structure
multi-tier-ansible/ ├── ansible.cfg ├── inventory/ ├── group_vars/ ├── frontend.yml ├── backend.yml ├── roles/ │   ├── frontend/ │   │   ├── tasks/ │   │   ├── templates/ │   │   │   └── backend-proxy.conf.j2 │   │   ├── vars/ │   │   └── meta/ │   └── backend/ │       ├── tasks/ │       ├── files/ │       │   └── app.py │       └── templates/ └── README.md
---

## 6. Step-by-Step Project Journey

### Step 1: Setting Up Ansible Control Node
- Installed Ansible on RHEL 9
- Configured inventory with frontend and backend hosts
- Enabled passwordless SSH
- Verified connectivity using ansible all -m ping

---

### Step 2: Backend Setup (First Backend Experience)

The backend is a *Python Flask application* that returns JSON data.

What it does:
- Runs on port 5000
- Provides a simple API response
- Returns hostname and a message

Key learning:
- Backend is a *service*, not a manual process
- Running python app.py manually is not production-ready

---

### Step 3: Backend as a systemd Service

To make the backend reliable:
- Created a systemd service
- Enabled it to start at boot
- Managed it using systemctl

Why this is important:
- Services must survive reboots
- Production systems do not rely on terminal sessions

---

### Step 4: Frontend Setup (Apache HTTPD)

Frontend responsibilities:
- Serve a basic HTML page
- Act as a reverse proxy
- Forward /api requests to backend

Apache was configured to:
- Enable proxy modules
- Forward /api to backend port 5000

---

## 7. Jinja2 Templates and Dynamic Configuration

Jinja2 templates were used to:
- Avoid hardcoding backend IP addresses
- Make the playbook reusable
- Support environment changes

### Issue Faced:
During playbook execution, the backend IP was *not resolving correctly* initially.

### Temporary Fix Used:
- A manual IP value was added during debugging

### Final Learning:
- Jinja2 is powerful but requires correct variable resolution
- Debugging templates is a real-world skill

---

## 8. API and /api Route Confusion (Important Learning)

Initially:
- The Flask app did not explicitly define /api
- Apache was forwarding /api, but backend did not recognize it

This resulted in:
- 404 errors
- 503 Service Unavailable

### Resolution:
- Apache reverse proxy handled /api
- Flask application remained clean without hardcoded paths

### Learning:
- Hardcoding API paths in application code is a bad practice
- Reverse proxy should handle routing logic

---

## 9. Common Errors Faced and Fixed

### Error 1: 503 Service Unavailable
Causes:
- Backend service not running
- Permission issues
- SELinux and firewall restrictions

Fix:
- Verified systemd service
- Checked logs using journalctl
- Allowed required ports
- Fixed permissions

---

### Error 2: Apache Proxy Permission Denied
Cause:
- Apache not allowed to connect to backend port

Fix:
- Enabled required permissions
- Verified Apache error logs

---

### Error 3: Jinja Template Variable Issues
Cause:
- Variable not resolving at runtime

Fix:
- Debugging variables
- Temporary manual IP assignment during testing

---

## 10. Verification Steps

- Backend verification using:

curl http://:5000

- Frontend verification using:
curl http://

- API through frontend:
curl http:///api

---

## 11. Automation with Ansible

What Ansible does in this project:
- Installs required packages
- Configures services
- Deploys files and templates
- Manages services
- Ensures idempotency

Why manual steps were done first:
- To understand the system
- To debug effectively
- Automation without understanding is risky

---

## 12. Git and GitHub Usage

This project is stored on GitHub to:
- Preserve work permanently
- Track learning progress
- Practice real DevOps workflows
- Share project publicly

This was my *first practical experience* using:
- git init
- git add
- git commit
- git push

---

## 13. Final Outcome

- Fully working multi-tier application
- Frontend and backend properly connected
- Automated using Ansible roles
- Errors documented and understood
- Project safely stored on GitHub

---

## 14. Author

*Rushi Gadhavi*  
Student RED HAT CERTIFIED SYSTEM ADMINISTRATOR | Learning Ansible, Linux, and DevOps fundamentals  

This project reflects my real learning journey, including mistakes, debugging, and understanding how real systems work.
