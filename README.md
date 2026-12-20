
# ❄️ WinterShield AI

### Winter Safety Intelligence & Community Assistance Platform

WinterShield AI is a web-based platform designed to help people understand winter-related environmental risks and access information about community assistance resources.

It combines live environmental data, location-based risk insights, a winter safety assistant, and a community assistance interface.

**Project Status:** Deployed on AWS and publicly accessible.

---

## 🌐 Live Links

- **Live Application:** https://wintershield-ai-240brc.amplify.app
- **Backend API:** https://p9ozsh6lfd.execute-api.ap-south-1.amazonaws.com/Prod/
- **Health Check:** https://p9ozsh6lfd.execute-api.ap-south-1.amazonaws.com/Prod/health
- **GitHub Repository:** https://github.com/ASHISH8652/WinterShield-AI-

---

## 🚀 Features

### 1. Winter Risk Dashboard
- Displays temperature, visibility, air quality, and wind information.
- Retrieves location-based environmental information.
- Provides risk levels, risk scores, and safety precautions.

### 2. Location-Based Safety
- Supports location-based risk assessment using latitude and longitude.
- Provides environmental information for selected locations.
- Helps users understand potential winter-related hazards.

### 3. Winter Help Network
- Displays assistance centre information.
- Provides inventory information.
- Includes a workflow for submitting assistance requests.

### 4. Winter AI Assistant
- Answers questions about cold-weather precautions.
- Provides fog and visibility safety information.
- Explains air quality and pollution precautions.
- Offers winter travel safety guidance.
- Provides information about warm clothing and assistance.

The current assistant supports a local rule-based fallback. Amazon Bedrock integration is part of the architecture but is not confirmed operational.

---

## 🛠️ Technology Stack

| Component | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Maps | Leaflet |
| Backend | Python, FastAPI |
| Serverless Adapter | Mangum |
| Cloud Hosting | AWS Amplify |
| Compute | AWS Lambda |
| API Management | Amazon API Gateway |
| Database | Amazon DynamoDB |
| Infrastructure | AWS SAM, CloudFormation |
| Environmental Data | Open-Meteo |
| AI Integration | Amazon Bedrock (not confirmed active) |

---

## 🏗️ System Architecture

```text
             Users
               |
               v
       AWS Amplify Frontend
               |
               v
       Amazon API Gateway
               |
               v
          AWS Lambda
         Python Backend
               |
       +-------+--------+
       |       |        |
       v       v        v
   Open-Meteo DynamoDB Winter Safety
   API        Tables   Assistant
                        |
                        v
                 Local Rule-Based
                     Fallback
```

---

## ☁️ AWS Deployment Information

The project is deployed using AWS services in the Mumbai region.

| AWS Resource | Configuration |
|---|---|
| AWS Region | ap-south-1 |
| Amplify App | wintershield-ai |
| Frontend Hosting | AWS Amplify |
| Lambda Function | WinterShieldAIBackend |
| CloudFormation Stack | WinterShieldAI |
| API Gateway Stage | Prod |
| Frontend Branch | main |
| Frontend Directory | frontend |

### Production URLs

**Frontend:**
https://wintershield-ai-240brc.amplify.app

**Backend:**
https://p9ozsh6lfd.execute-api.ap-south-1.amazonaws.com/Prod/

### Production API Configuration

The frontend uses the deployed AWS API URL.

In `frontend/js/api.js`:

```javascript
const API_URL = "https://p9ozsh6lfd.execute-api.ap-south-1.amazonaws.com/Prod";
```

---

## 🔌 Backend API Endpoints

Base URL:

```text
https://p9ozsh6lfd.execute-api.ap-south-1.amazonaws.com/Prod
```

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Backend health check |
| POST | `/risk` | Calculate winter risk |
| GET | `/risk/live` | Get live environmental risk |
| GET | `/centres` | Get assistance centres |
| GET | `/inventory` | Get available inventory |
| POST | `/requests` | Submit assistance request |
| GET | `/requests/{request_id}` | Retrieve assistance request |
| POST | `/chat` | Winter AI Assistant |

### Health Check Example

```http
GET /health
```

Expected response:

```json
{
  "status": "healthy",
  "project": "WinterShield AI"
}
```

### Live Risk Example

```http
GET /risk/live?latitude=20.2961&longitude=85.8245
```

This endpoint retrieves environmental information for the requested coordinates.

---

## 💻 Run Locally

### 1. Clone the Repository

```bash
git clone https://github.com/ASHISH8652/WinterShield-AI-.git

cd WinterShield-AI-
```

### 2. Create Python Environment

Windows PowerShell:

```powershell
py -3.12 -m venv .venv312

.\.venv312\Scripts\Activate.ps1
```

### 3. Install Dependencies

If `backend/requirements.txt` exists:

```bash
pip install -r backend/requirements.txt
```

### 4. Configure AWS Environment

For AWS-backed local operations, configure an AWS CLI profile with the necessary permissions.

```powershell
$env:AWS_PROFILE = "wintershield-dev"

$env:AWS_DEFAULT_REGION = "ap-south-1"
```

Never commit AWS credentials or access keys.

### 5. Run Backend

If the FastAPI application is exposed as `app` in `backend/main.py`:

```bash
uvicorn backend.main:app --reload --host 127.0.0.1 --port 8000
```

Adjust the module path if the application's entry point differs.

### 6. Open Frontend

Serve the `frontend` directory using a local static server.

For local testing, configure the frontend to use the local backend. Restore the AWS API URL before production deployment.

---

## 🧪 Testing

The project development process included:

- Python unit testing using pytest.
- A reported test run with 32 tests passing.
- AWS SAM build validation.
- SAM template lint validation.
- AWS Lambda deployment.
- API Gateway health-check verification.
- Frontend-to-backend integration testing.
- Production CORS verification.

Run tests using:

```bash
python -m pytest -v
```

---

## ⚠️ Known Limitations

1. **Amazon Bedrock:** Bedrock invocation was attempted but encountered an AWS model-access or quota issue. Generative AI functionality is not confirmed operational.

2. **AI Assistant:** The current local rule-based fallback supports predefined winter safety topics. It is not a fully operational generative AI assistant.

3. **Assistance Network:** Centre and inventory records may contain demonstration data. Verify availability with the relevant organisation.

4. **Assistance Requests:** Request submission is a demonstration workflow and does not guarantee that assistance will be dispatched or delivered.

5. **Environmental Information:** Live information depends on external data-provider availability and data freshness.

6. **Security:** The current public API is intended for hackathon demonstration. Authentication, authorization, and rate limiting should be added before production use.

---

## 🔮 Future Improvements

- Enable and verify Amazon Bedrock generative AI.
- Integrate verified community assistance centres.
- Add authentication and authorization.
- Improve real-time environmental monitoring.
- Add multilingual support.
- Improve mobile accessibility.
- Add stronger API security and rate limiting.
- Expand automated integration and end-to-end testing.

---

## 🏆 Hackathon Project

Built for **Winter Hacks 2026**, organized by WeMakeDevs in collaboration with AWS.

WinterShield AI explores how cloud-hosted environmental intelligence and community assistance workflows can help people make safer decisions during winter conditions.

---

## 👨‍💻 Project Links

- Live Demo: https://wintershield-ai-240brc.amplify.app
- GitHub: https://github.com/ASHISH8652/WinterShield-AI-

---

**WinterShield AI — Building a safer winter through technology. ❄️**
