# DevOps Home Assignment - AWS Infrastructure Deployment

This project deploys a **frontend service** on **AWS S3 + CloudFront** using **Terraform**, **Terragrunt**, and **GitHub Actions**.

---

## 🚀 Features
- Terraform IaC for AWS resources
- Terragrunt for environment management
- CI/CD pipeline with GitHub Actions
- Secure credential management using GitHub Secrets

---

## ⚙️ Setup Instructions

1. Clone this repo:
   ```bash
   git clone https://github.com/<your-username>/devops-home-assignment.git
   cd devops-home-assignment
   ```

2. Configure AWS credentials via GitHub Secrets:
   - `AWS_ACCESS_KEY_ID`
   - `AWS_SECRET_ACCESS_KEY`

3. Update `terragrunt/*/terragrunt.hcl` if you want different bucket names or regions.

4. Deploy manually (optional):
   ```bash
   cd terragrunt/dev
   terragrunt init
   terragrunt apply
   ```

5. The GitHub Actions workflow (`.github/workflows/pipeline.yml`) will run on pushes to `main` and:
   - Deploy infra (terragrunt)
   - Run the Python script that filters products JSON and uploads to S3

---

## 🏷️ Tags Used
| Tag Name | Example Value         |
|-----------|----------------------|
| Name      | ProductCloudFront    |
| Creator   | Brundha              |
| Terraform | true                 |

---
