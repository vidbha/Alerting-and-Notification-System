# 🚨 Alerting & Notification Platform

A lightweight backend **alerting and notification system** built in **Python (FastAPI)**.  
The project is **modular, extensible, and robust**, designed around the provided PRD.  

It allows administrators to manage alerts with visibility rules and ensures end-users receive persistent, recurring notifications until acknowledged or expired.

---

## ✨ Key Features

### 🔹 Admin Functionality
- **Create & Manage Alerts** – Full CRUD operations with titles, messages, and severity levels (`INFO`, `WARNING`, `CRITICAL`).
- **Targeted Visibility** – Deliver alerts to an entire organization, specific teams, or individual users.
- **Lifecycle Management** – Define start & expiry times for alerts.
- **Reminder Control** – Enable or disable 2-hour recurring reminders per alert.

### 🔹 End-User Functionality
- **Receive Notifications** – Users get alerts based on org/team/user targeting.
- **Persistent Reminders** – Alerts notify every 2 hours until acknowledged/snoozed.
- **Snooze & Acknowledge** – Users can snooze for a day or mark alerts as read.

### 🔹 System & Analytics
- **Analytics Dashboard** – Summary of key metrics:
  - Total alerts created
  - Read vs. delivered rates
  - Snooze counts

---

## 🏗️ Design & Architecture

The system is structured using **clean code** & **OOP principles**.

- **Single Responsibility Principle (SRP)**  
  - `api/` → HTTP endpoints  
  - `services/` → Business logic  
  - `models/` → Database schema (SQLAlchemy ORM)  
  - `channels/` → Notification delivery channels  

- **Strategy Design Pattern**  
  - `INotificationChannel` → Base interface (`base_channel.py`)  
  - `in_app_channel.py` → Concrete in-app channel  
  - Extensible for **Email/SMS** in the future  
  - `NotificationDispatcher` works with any channel without tight coupling  

---

## 🛠️ Tech Stack

- **Framework**: FastAPI  
- **Database**: SQLite (via SQLAlchemy ORM)  
- **Validation**: Pydantic  
- **Server**: Uvicorn  

---

## ⚙️ Setup & Installation

### 1. Clone the Repository
```bash
git clone <your-repository-url>
cd alerting-system
```

### 2. Create a Virtual Environment
```bash
# For Mac/Linux
python3 -m venv venv
source venv/bin/activate

# For Windows
python -m venv venv
.env\Scriptsctivate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
Copy the example env file:
```bash
# Mac/Linux
cp .env.example .env

# Windows
copy .env.example .env
```

### 5. Initialize & Seed the Database
```bash
python seed_data.py
```
This creates `alert_system.db`, sets up tables, and seeds with 4 sample users & teams.

---

## 🚀 Running the Application

The app has **two main components** that must run separately.

### 1. Run the API Server
Starts FastAPI on `http://127.0.0.1:8000`
```bash
python main.py
```

### 2. Run the Reminder Scheduler
Simulates cron jobs & dispatches reminders.
```bash
python src/scheduler/reminder_job.py
```

---

## 🧪 How to Test

1. Open Swagger UI → [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)  
2. **Create an Alert**  
   - `POST /admin/alerts/` → Create org-wide alert with future expiry.  
3. **Run Scheduler**  
   ```bash
   python src/scheduler/reminder_job.py
   ```
   → Notifications sent to 4 seeded users.  
4. **Check as User**  
   - `GET /user/notifications/` → View received alerts.  
5. **Snooze Alert**  
   - `POST /user/notifications/{alert_id}/snooze`  
6. **Run Scheduler Again**  
   - This time, no reminders for snoozed alert.  

---

## 📊 Future Enhancements
- Add **Email** & **SMS** channels  
- UI Dashboard for alerts & analytics  
- Role-based authentication for admins/users  

---

## 📜 License
MIT License – Free to use and modify.  
