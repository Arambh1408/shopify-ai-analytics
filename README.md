 AI-Powered Shopify Analytics Backend

 Project Overview

This project is a **mini AI-powered analytics backend** designed to answer natural-language business questions for a Shopify store.

The system allows a user to ask questions like:
- “What are my top selling products?”
- “How much inventory should I reorder?”
- “Which products may go out of stock?”

The backend processes these questions using an **AI-style agent workflow** and returns **simple, business-friendly answers**.

---

Architecture Overview

The application is split into **two services**:

 1️⃣ Rails API (Backend Gateway)
- Accepts user questions via REST API
- Validates input
- Forwards requests to the Python AI service
- Returns formatted responses

2️⃣ Python AI Service (Agent Layer)
- Built using FastAPI
- Understands user intent (sales, inventory, etc.)
- Simulates AI reasoning (mocked ShopifyQL logic)
- Returns business-friendly insights

Client → Rails API → Python AI Service → Rails API → Client


---

# Tech Stack

- **Backend API**: Ruby on Rails (API-only)
- **AI Service**: Python (FastAPI)
- **Communication**: HTTP / JSON
- **Database**: Not required (mocked analytics)
- **AI / LLM**: Mocked logic (LLM-ready design)

---

## Project Structure
rails_api/
├── app/controllers/api/v1/questions_controller.rb
├── config/routes.rb
├── python_ai_service/
│ └── main.py
└── README.md


---

##  Prerequisites

Make sure you have the following installed:

- Ruby (3.x)
- Rails (8.x)
- Python (3.9+)
- pip
- Git

---

 How to Run the Project

# Step 1: Start the Rails API
cd rails_api
rails s


# Step 2: Start the Python AI Service

cd rails_api/python_ai_service
python -m pip install fastapi uvicorn
python -m uvicorn main:app --reload

# Sample API Request
Request Body
{
  "store_id": "demo-store",
  "question": "What are my top selling products?"
}

Sample Response
{
  "answer": "Your top selling product last week was T-shirt with 120 units sold.",
  "confidence": "high"
}



