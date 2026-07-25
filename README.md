# AI Incoming Request Processing Workflow

# Overview

This project is an AI-powered customer support system built using **Python**, **Streamlit**, and **Google Gemini AI**.

The application accepts customer requests, classifies them into different request types, determines their urgency, executes the appropriate workflow, and stores the request history in a CSV file.

---

# Features

- AI-powered request classification using Google Gemini
- Detects urgency (Low, Medium, High, Critical)
- Supports four request types:
  - Complaint
  - General Enquiry
  - Service Request
  - Escalation / Urgent
- Executes different workflows based on the request type
- Displays request type, urgency, reason, and workflow actions
- Stores processed requests in `request_logs.csv`

---

# Technologies Used

- Python
- Streamlit
- Google Gemini API
- CSV
- python-dotenv

---

# Project Structure

```text
Incoming_Request_Processing_Workflow/
│
├── app.py
├── classifier.py
├── workflow.py
├── logger.py
├── request_logs.csv
├── requirements.txt
├── README.md
└── assets/
```


# Workflow

                Customer Request
                       │
                       ▼
              AI Classification
                       │
                       ▼
        Request Type + Urgency
                       │
     ┌─────────┬─────────┬─────────┬─────────┐
     ▼         ▼         ▼         ▼
 Complaint  General   Service   Escalation
            Enquiry   Request    / Urgent
     │         │         │         │
     ▼         ▼         ▼         ▼
 Execute   Execute   Execute   Execute
 Workflow  Workflow  Workflow  Workflow
     └─────────┴─────────┴─────────┘
                       │
                       ▼
              Save to CSV Log
                       │
                       ▼
            Display Results


---

# How to Run

# 1. Install the required packages

```bash
pip install -r requirements.txt
```

### 2. Create a `.env` file

```text
GOOGLE_API_KEY=YOUR_API_KEY
```

### 3. Run the application

```bash
streamlit run app.py
```

---

# Sample Requests

# Complaint

```text
I have been charged twice for my last payment.
```

# General Enquiry

```text
How can I reset my account password?
```

# Service Request

```text
Please update my registered mobile number.
```

# Escalation / Urgent

```text
My bank account has been hacked and ₹50,000 has been transferred without my permission. Please resolve this immediately.
```

---

# Sample Output

The application displays:

- Request Type
- Urgency
- AI-generated Reason
- Workflow Actions

# Example

```text
Request Type : Escalation / Urgent

Urgency : Critical

Reason : Potential security breach requiring immediate human intervention.

Actions:

✅ Urgent Case Flagged
✅ Human Review Requested
✅ Supervisor Notified
✅ Urgent Acknowledgement Generated
✅ Automatic Resolution Paused
```

---

# Screenshots

# Home Page

![Home Page](assets/Screenshots/home_page.png)

# Complaint Workflow

![Complaint Workflow](assets/Screenshots/complaint.png)

# General Enquiry Workflow

![General Enquiry Workflow](assets/Screenshots/general_enquiry.png)

# Service Request Workflow

![Service Request Workflow](assets/Screenshots/service_request.png)

# Escalation / Urgent Workflow

![Escalation Workflow](assets/Screenshots/escalation.png)

# CSV Log

![Request Log](assets/Screenshots/CSV_Log.png)

---

# Future Improvements

- Database integration (SQLite/MySQL)
- Email notifications
- Analytics dashboard
- User authentication and role management
- Real-time monitoring and reporting

---

# Author

**Soham Targude**

Final Year B.Tech – Computer Science and Engineering (Data Science)

VIT Vellore