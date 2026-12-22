# EC2-test
A small Python app to test deploying to EC2.

- backend/         Flask API: /health, /status (gunicorn, port 5000)
- frontend/        Static page served by nginx on port 80; proxies to the backend
- infrastructure/  terraform/ (AWS resources), deploy/ (compose file and script for the server)

## Setup
1. GitHub: create the `production` environment, limited to `main`.
2. In infrastructure/terraform: `terraform init && terraform apply`
   (instance_id, instance_role_name, github_subject).
3. Add repo variables AWS_REGION, AWS_ROLE_ARN (role_arn output), INSTANCE_ID.
4. The server needs Docker, the Compose plugin, AWS CLI v2 and SSM agent online.
   Free port 80 (stop any old copy of the app). Open port 80 in the security group.
