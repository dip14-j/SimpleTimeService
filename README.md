# SimpleTimeService
 
A minimalist, container-ready microservice that returns the current timestamp and the client’s IP address in JSON format.
 
Designed for **Docker**, **Kubernetes**, and **cloud-native environments**.
 
---
 
## 📌 Features
 
* Lightweight HTTP service
* Returns **UTC timestamp** in ISO-8601 format
* Detects **real client IP** (proxy / load balancer aware)
* Stateless and scalable
* Dockerized
* Runs as a **non-root user**
* Kubernetes-friendly
 
---
 
## 📦 API Specification
 
### Endpoint
 
```
GET /
```
 
### Response (JSON)
 
```json
{
  "timestamp": "2025-12-14T18:15:30Z",
  "ip": "203.0.113.42"
}
```
 
### Notes
 
* `timestamp` is always in **UTC**
* `ip` is extracted from:
 
  * `X-Forwarded-For` header (if present)
  * Falls back to direct client IP
 
---
 
## 🛠️ Tech Stack
 
* **Language:** Python 3.12
* **Framework:** Flask
* **Container:** Docker
* **Runtime Port:** 8080
 
---
 
## 📁 Project Structure
 
```
simple-time-service/
├── app.py
├── requirements.txt
├── Dockerfile
└── README.md
```
 
---
 
## 🚀 Running Locally (Without Docker)
 
### 1️⃣ Install dependencies
 
```bash
pip install -r requirements.txt
```
 
### 2️⃣ Run the application
 
```bash
python app.py
```
 
### 3️⃣ Test
 
```bash
curl http://localhost:8080/
```
 
---
 
## 🐳 Running with Docker
 
### 1️⃣ Build the image
 
```bash
docker build -t simpletimeservice:1.0.0 .
```
 
### 2️⃣ Run the container
 
```bash
docker run -p 8080:8080 simpletimeservice:1.0.0
```
 
### 3️⃣ Test
 
```bash
curl http://localhost:8080/
```
### Pull from dockerhub
 
```bash
docker pull dip424748/simpletimeservice:1.0.0
```
---
 
## 🔐 Security Considerations
 
* Runs as a **non-root user** inside the container
* No secrets or credentials required
* Minimal attack surface
* Stateless service
 
---
 
## ☸️ Kubernetes Compatibility
 
This service is suitable for:
 
* Kubernetes Deployments
* Horizontal Pod Autoscaling (HPA)
* Ingress controllers (NGINX, ALB, etc.)
 
### Client IP Handling
 
When deployed behind an Ingress or LoadBalancer, the service correctly reads:
 
```
X-Forwarded-For
```
 
---
 
## 🧪 Example Output
 
```json
{
  "timestamp": "2025-12-14T18:15:30Z",
  "ip": "127.0.0.1"
}
```
 
---
 
## ⚠️ Important Notes 
 
* JSON object key order is **not guaranteed**
* Clients should access fields by name (`timestamp`, `ip`)
* Designed intentionally to be simple and minimal
 
---
 
## 📄 License
 
MIT License
 
---
 
## ✨ Author
 
Built as a minimalist cloud-native microservice for Docker & Kubernetes environments.