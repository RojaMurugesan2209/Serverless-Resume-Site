# Serverless Resume Site

S3 + CloudFront, API Gateway + Lambda + DynamoDB, Terraform, GitHub Actions (OIDC).

`bootstrap/` runs once locally; pushes to `main` deploy everything else.

<img width="1344" height="756" alt="image" src="https://github.com/user-attachments/assets/26ec0121-939a-4509-bb4f-22c8fd767b98" />

This architecture diagram illustrates a Serverless Resume Site on AWS—a cloud-hosted personal website that uses AWS managed services to serve static web pages, track visitor counts, and automate deployments without managing any servers.

It is organized into two main workflows:

1.Visitor Experience (Serving the Site & Tracking Views)
   --> Visitor → CloudFront HTTPS → Private S3 bucket: When someone visits the resume site, their request goes through Amazon CloudFront over HTTPS for fast, secure content delivery. CloudFront fetches the website files (HTML, CSS, JavaScript) from a Private S3 bucket, keeping the bucket inaccessible directly from the public internet.
   --> Visitor → Lambda Function URL → DynamoDB counter: To track page views, the visitor's browser sends a request to an AWS Lambda Function URL (a dedicated HTTPS endpoint for a serverless function). The Lambda function executes backend code to increment and read the view count stored in a DynamoDB counter (a NoSQL database).

2. Automated Deployment (CI/CD)
   --> GitHub Actions → OIDC role → Private S3 bucket: Whenever the site owner pushes code updates to GitHub, GitHub Actions automatically deploys the new frontend files. Instead of using static, long-lived AWS access keys, it authenticates securely via an OIDC (OpenID Connect) role to upload the updated files to the Private S3 bucket.
   --> GitHub Actions → Lambda Function URL: GitHub Actions also handles deploying backend code updates directly to the Lambda function.

Why This Design Works Well:
   --> Serverless & Low-Cost: Every component scales automatically and bills based on usage, avoiding idle server costs.
   --> Secure by Default: Using CloudFront with a private S3 bucket protects storage assets, while OIDC eliminates the security risk of storing permanent AWS credentials in GitHub.  
