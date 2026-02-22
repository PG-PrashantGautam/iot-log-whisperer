# <p align="center">🔍 IoT Log Whisperer</p>
<p align="center"><b>Autonomous IT Ops & CloudWatch Troubleshooting</b></p>

<p align="center">
  <img src="https://img.shields.io/badge/AWS-232F3E?style=for-the-badge&logo=amazon-aws&logoColor=white" />
  <img src="https://img.shields.io/badge/Amazon%20Bedrock-FF9900?style=for-the-badge&logo=amazon-aws&logoColor=white" />
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
</p>

## 📖 Overview
Troubleshooting IoT device anomalies—like random disconnects, failed publishes, and MQTT throttling—is a repetitive manual task. This project deploys an autonomous AI Agent that acts as a Level 1 responder, turning a 15-minute log search into a 15-second conversational summary.

## 🏗️ Architecture
![Architecture Diagram](iot_log_whisperer_architecture.png)
*(Note: Ensure you place your Kiro diagram image in the repo and name it `iot_log_whisperer_architecture.png`)*

## 🛠️ Tech Stack
* **AI Orchestration:** Amazon Bedrock (Claude 3.5 Sonnet)
* **Compute:** AWS Lambda (Python)
* **Data Source:** Amazon CloudWatch Logs Insights (`AWSIotLogsV2`)
* **Frontend:** Streamlit via AWS App Runner
* **Security:** AWS WAF & IAM Least Privilege

## 🚀 Deployment Runbook

### Phase 1: The Execution Layer (Lambda)
1. Navigate to the IAM Console and create a Lambda Execution Role with permissions for `logs:StartQuery` and `logs:GetQueryResults`.
2. Open the AWS Lambda Console and create a Python 3.12 function.
3. Paste the contents of `lambda_function.py` and attach your IAM role.

### Phase 2: AI Orchestration (Amazon Bedrock)
1. Open Amazon Bedrock and navigate to "Agents".
2. Create an Agent using `Claude 3.5 Sonnet` and provide instructions to act as an IoT troubleshooter.
3. Create an **Action Group**, link it to your Lambda function, and define the OpenAPI schema for log querying.
4. Save, Prepare, and create an Alias. Note the `Agent ID` and `Alias ID`.

### Phase 3: The Frontend (App Runner & WAF)
1. Update `app.py` locally with your specific `AGENT_ID` and `ALIAS_ID`.
2. Deploy the container using AWS App Runner via the provided `Dockerfile`.
3. In the WAF Console, create an IP-Set with your secure public IPs.
4. Attach a Regional Web ACL to the App Runner service to restrict access.

## 💻 Local Testing
To run the Streamlit UI locally:
```bash
pip install -r requirements.txt
streamlit run app.py
