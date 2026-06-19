# 🏢 SmartSpace AI Matcher

SmartSpace AI Matcher is an AI-powered workspace analysis application that helps users identify the most suitable office environment based on their requirements.

Users can upload multiple office images and describe their ideal workspace, such as:

- Best office for a day shift
- Best office for a night shift
- Most collaborative workspace
- Best office for rainy season theme
- Modern minimalist workspace
- Creative startup environment

The application uses Google's Gemini Vision model to compare uploaded office images, understand the user's requirement, and recommend the best match with detailed reasoning.

---

# 📌 Project Objective

Organizations spend significant effort designing workspaces that improve productivity, collaboration, and employee satisfaction.

Instead of manually evaluating office layouts, SmartSpace AI Matcher leverages Generative AI and Computer Vision to:

- Analyze multiple office images
- Compare workspaces against user requirements
- Identify the best matching office
- Explain the decision using AI-generated reasoning

---

# 🚀 Features

### Multi-Image Upload

Upload multiple office images simultaneously.

### AI-Powered Workspace Comparison

Gemini Vision analyzes all uploaded images together and compares them.

### Natural Language Queries

Users can ask questions such as:

- Which office is best for daytime work?
- Which office is best for a collaborative team?
- Which office suits a rainy-season theme?
- Which office has better lighting?

### Intelligent Recommendations

The AI:

- Selects the best image
- Assigns a score
- Explains the reasoning
- Compares against alternative options

### Modern Glassmorphism UI

Responsive interface featuring:

- Image gallery
- Workspace upload section
- AI analysis panel
- Modern glass-card design

---

# 🏗️ Solution Architecture

```text
User
 │
 ▼
Flask Web Application
 │
 ├── Upload Images
 │
 ├── Save Images Locally
 │
 └── Send Images + Query
         │
         ▼
   Gemini Vision API
         │
         ▼
   AI Workspace Analysis
         │
         ▼
   Recommendation Result
         │
         ▼
     User Interface
```

---

# 🛠 Technology Stack

| Layer | Technology |
|---------|------------|
| Frontend | HTML |
| Styling | CSS |
| Backend | Flask |
| AI Engine | Google Gemini 2.5 Flash |
| Containerization | Docker |
| Infrastructure | Terraform |
| Registry | Amazon ECR |
| Compute | Amazon ECS Fargate |
| Networking | Amazon VPC |
| Security | IAM Roles |
| Monitoring | CloudWatch Logs |
| Version Control | Git & GitHub |

---

# 📂 Project Structure

```text
smartspace-ai/
│
├── app.py
├── ai_service.py
├── requirements.txt
├── Dockerfile
│
├── templates/
│   └── index.html
│
├── static/
│   └── css/
│       └── style.css
│
├── uploads/
│
└── terraform/
    ├── provider.tf
    ├── variables.tf
    ├── ecr.tf
    ├── network.tf
    ├── iam.tf
    ├── ecs.tf
    └── outputs.tf
```

---

# 🔍 File Explanation

## app.py

Main Flask application.

Responsibilities:

- Handles user requests
- Accepts image uploads
- Stores uploaded images
- Sends images to Gemini service
- Displays AI results

---

## ai_service.py

AI integration layer.

Responsibilities:

- Connects to Gemini API
- Converts uploaded images into Gemini-compatible format
- Builds prompts dynamically
- Compares uploaded images
- Returns AI-generated recommendations

---

## requirements.txt

Contains Python dependencies.

Example:

```text
Flask
google-genai
python-dotenv
gunicorn
```

---

## Dockerfile

Packages the application into a portable container.

Benefits:

- Consistent deployment
- Environment independence
- Production-ready execution

---

## templates/index.html

Frontend page.

Responsibilities:

- Upload form
- User query form
- Image gallery
- AI results display

---

## static/css/style.css

Provides application styling.

Includes:

- Glassmorphism UI
- Responsive layout
- Image gallery design
- Modern workspace theme

---

# ☁️ Infrastructure as Code

Infrastructure is provisioned using Terraform.

---

## provider.tf

Configures AWS provider.

---

## ecr.tf

Creates Amazon Elastic Container Registry.

Purpose:

- Store Docker images
- Enable ECS deployments

---

## network.tf

Creates networking resources:

- VPC
- Public Subnet
- Internet Gateway
- Route Tables
- Security Groups

Purpose:

- Provide internet connectivity
- Allow access to application

---

## iam.tf

Creates IAM execution role.

Purpose:

- Allow ECS to pull images
- Allow ECS to send logs to CloudWatch

---

## ecs.tf

Deploys:

- ECS Cluster
- ECS Service
- ECS Task Definition
- CloudWatch Log Group

Purpose:

- Run application containers serverlessly

---

## outputs.tf

Exports useful values such as:

- ECR Repository URL

---

# 🐳 Docker Deployment Workflow

### Build Image

```bash
docker build -t smartspace-ai .
```

### Run Container

```bash
docker run -p 5000:5000 \
-e GEMINI_API_KEY=<your_key> \
smartspace-ai
```

---

# ☁️ AWS Deployment Workflow

## Step 1

Create ECR Repository.

```bash
terraform apply \
-target=aws_ecr_repository.app_repo
```

---

## Step 2

Authenticate Docker.

```bash
aws ecr get-login-password
```

---

## Step 3

Push Docker Image.

```bash
docker tag
docker push
```

---

## Step 4

Deploy ECS Infrastructure.

```bash
terraform apply
```

---

# 🔐 Security Considerations

### Environment Variables

Gemini API key is stored outside application code.

### IAM Roles

Least-privilege permissions used for ECS execution.

### Security Groups

Only required ports are exposed.

### Infrastructure as Code

Entire infrastructure is reproducible through Terraform.

---

# ⚠️ Challenges Faced During Development

## UI Layout Issues

Initial CSS modifications broke the layout.

Resolution:

- Refactored CSS
- Added responsive gallery
- Improved glassmorphism design

---

## Image Display Problems

Uploaded images were not rendering correctly.

Resolution:

- Verified Flask upload route
- Fixed image rendering logic
- Added gallery support

---

## Prompt Engineering Challenges

Initial AI responses described images without answering user questions.

Resolution:

- Redesigned prompts
- Forced image comparison logic
- Added reasoning and comparison sections

---

## Gemini API Availability Errors

Encountered:

```text
503 UNAVAILABLE
```

Reason:

High demand on Gemini service.

Resolution:

- Added exception handling
- Implemented graceful error responses

---

## Terraform State Management

State files contained deployment metadata.

Resolution:

- Removed state files from repository
- Added proper .gitignore entries

---

# 📈 Future Enhancements

- S3 image storage
- CI/CD with GitHub Actions
- Custom domain integration
- HTTPS using ACM
- Secrets Manager integration
- Multi-user support
- Office scoring dashboard
- Workspace trend analytics

---

# 🎯 Key Learnings

Through this project, I gained hands-on experience with:

- Flask application development
- AI Vision integration
- Prompt engineering
- Docker containerization
- Amazon ECR
- Amazon ECS Fargate
- IAM roles and permissions
- VPC networking
- CloudWatch logging
- Terraform Infrastructure as Code
- End-to-end cloud deployment

---

# 📧 Author

**Suhana**

Cloud / DevOps Engineer

Built as a hands-on project to combine Generative AI, Cloud Infrastructure, Docker, Terraform, and AWS deployment practices into a complete production-style workflow.
