# AWS EC2 Deployment Guide

Recommended host: `g6e.4xlarge`, Ubuntu 24.04 LTS, 1-2TB gp3 SSD, NVIDIA L40S 48GB.

1. Install Docker, Docker Compose plugin, NVIDIA driver, and NVIDIA container toolkit.
2. Clone the repo and create `.env` from `.env.example`.
3. Set strong `JWT_SECRET`, `ADMIN_PASSWORD`, MinIO credentials, domain, CORS origins, and trusted hosts.
4. Point DNS `ai.yourdomain.com` to the EC2 public IP.
5. Start core services:

```bash
docker compose up -d --build
```

6. Start vLLM on GPU hosts:

```bash
docker compose --profile gpu up -d vllm
```

7. Place Cloudflare, AWS security groups, or Nginx allowlisting in front of the service for selected users only.
8. Run backups:

```powershell
.\scripts\backup.ps1
```

Production hardening checklist: HTTPS certbot, SSH key-only access, least-privilege IAM, encrypted EBS, automated snapshots, Docker log rotation, restore drills, admin audit review, and dependency scanning.

