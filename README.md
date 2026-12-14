# AgroSmart-
AgroSmart is a smart agriculture web application designed to help farmers manage farming activities efficiently. It provides crop disease diagnosis, weather updates, crop advisory, irrigation management, crop calendar, crop diary, and farmer community features.  Tech Stack: Python, Flask, HTML, CSS, JavaScript, PostgreSQL.
# 🌾 AgroSmart – Intelligent Farming for Every Farmer

<p align="center">
  <b>A Smart Agriculture Web Application for Modern Farmers</b>
</p>

<p align="center">
  Built with Python, Flask, PostgreSQL, HTML, CSS and JavaScript.
</p>

---

## 📌 About The Project

**AgroSmart** is a web-based smart agriculture management platform designed to help farmers manage their agricultural activities efficiently using digital technology.

The platform brings essential farming tools and services together in one place, including AI-based crop disease diagnosis, live weather information, crop advisory, irrigation management, crop planning, fertilizer guidance, yield calculation, and a farmer community.

AgroSmart aims to make farming more organized, accessible, and technology-driven.

## 🎯 Project Objectives

- Provide farmers with useful digital agriculture tools.
- Help identify crop-related problems through AI-based diagnosis.
- Provide weather updates and farming-related advice.
- Support crop planning and agricultural record management.
- Help farmers organize irrigation and fertilizer-related activities.
- Create a platform for farmers to communicate and share knowledge.
- Provide secure user accounts and administrative management.

## ✨ Features & Modules

### 👨‍🌾 1. Farmer Authentication & Dashboard
- Farmer registration and login.
- Personal farmer profile.
- User dashboard.
- Account settings and activity history.

### 🧠 2. AI Crop Disease Diagnosis
- AI-based crop diagnosis interface.
- Image-based crop problem analysis.
- AI-generated information and suggestions.

### 🌦️ 3. Weather Information
- Current weather information.
- Temperature and humidity.
- Wind speed and direction.
- Five-day weather forecast.
- Rain alerts and farming-related weather advice.

### 🌱 4. Crop Advisor
- Crop-related advisory interface.
- Agricultural guidance for farmers.

### 💧 5. Irrigation Management
- Irrigation management module.
- Support for planning farming water requirements.

### 📅 6. Crop Calendar
- Add crop planning entries.
- Record sowing and harvest-related information.
- Save and manage crop calendar entries.

### 📖 7. Crop Diary
- Maintain daily farming notes.
- Record crop information.
- Track farming activities and observations.

### 🧪 8. Fertilizer Module
- Fertilizer-related farming guidance and calculator interface.

### 📊 9. Yield Calculator
- Agricultural yield calculation interface.
- Support for crop production estimation.

### 👥 10. Farmer Community
- Create and share posts.
- Like and reply to posts.
- Follow other farmers.
- Direct messaging.
- Notifications.
- Farmer profiles and community interaction.

### 🛡️ 11. Admin Panel
- View and manage farmer accounts.
- Manage community posts.
- Monitor user activities and logs.
- View crop statistics.
- Manage platform-related records.

### 👑 12. Super Admin
- All regular admin capabilities.
- Promote members to admin.
- Demote admins to regular members.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend Programming |
| Flask | Web Framework |
| HTML5 | Frontend Structure |
| CSS3 | Styling and UI Design |
| JavaScript | Interactive Functionality |
| PostgreSQL | Database Management |
| AI API | AI-Based Diagnosis |
| OpenWeather API | Weather Information |
| Git & GitHub | Version Control |

## 📂 Project Structure

```text
AgroSmart/
│
├── app.py
├── database.py
├── ai_service.py
├── agro_db.sql
├── backup.sql
├── requirements.txt
├── render.yaml
├── RUN_GUIDE.txt
├── .env.example
├── .gitignore
│
├── static/
│   ├── CSS Files
│   ├── JavaScript Files
│   └── Images
│
├── templates/
│   ├── login.html
│   ├── dashboard.html
│   ├── weather.html
│   ├── ai_diagnosis.html
│   ├── crop_advisor.html
│   ├── crop_calendar.html
│   ├── crop_diary.html
│   ├── community.html
│   └── Admin Templates
│
├── tests/
│   ├── test_ai_service.py
│   └── test_live_ai.py
│
└── .github/
    └── agents/
```

## 🗄️ Database Design

AgroSmart uses PostgreSQL for storing farmer information, agricultural records, and community activities.

### Main Database Tables

1. farmers
2. login_history
3. activity_log
4. crop_diary
5. crop_calendar_entries
6. community_posts
7. community_likes
8. community_replies
9. community_messages
10. community_follows
11. community_shares
12. notifications

The database schema is available in `agro_db.sql`.

## ⚙️ Installation & Setup

Follow these steps to run AgroSmart locally.

### 1. Clone the Repository

```bash
git clone https://github.com/adbalwarraj111/AgroSmart-.git
```

### 2. Navigate to Project Folder

```bash
cd AgroSmart-
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Setup PostgreSQL Database

Create a database named:

```sql
CREATE DATABASE agrosmart;
```

Import the database schema:

```bash
psql -U postgres -d agrosmart -f agro_db.sql
```

### 7. Configure Environment Variables

Create a `.env` file in the project root directory.

Add the required configuration:

```env
SECRET_KEY=your_secret_key

OPENWEATHER_API_KEY=your_openweather_api_key

AI_PROVIDER=groq
AI_MODEL=llama-3.3-70b-versatile
AI_VISION_MODEL=qwen/qwen3.8-27b
GROQ_API_KEY=your_groq_api_key

DB_NAME=agrosmart
DB_USER=postgres
DB_PASSWORD=your_database_password
DB_HOST=localhost
DB_PORT=5432
```

Replace the placeholder values with your actual credentials.

**Important:** Never upload your `.env` file, passwords, or API keys to GitHub.

### 8. Run the Application

```bash
python app.py
```

### 9. Open in Browser

```text
http://127.0.0.1:5000
```

AgroSmart should now be available locally.

## ☁️ Deployment

The project includes a `render.yaml` configuration for cloud deployment using:

- Render – Web Application Hosting.
- Neon – Cloud PostgreSQL Database.

Refer to `RUN_GUIDE.txt` for deployment configuration details.

## 🔐 User Roles

| Role | Access |
|---|---|
| Member | Farmer features and dashboard |
| Admin | Admin dashboard, farmer management, posts and logs |
| Super Admin | Admin features and role management |

## 🚀 Future Scope

- Improve AI-based crop disease detection.
- Add more regional language support.
- Enhance crop recommendation capabilities.
- Introduce advanced agricultural analytics.
- Improve mobile responsiveness.
- Integrate additional smart farming services.

## 🎓 Project Information

**Project Name:** AgroSmart

**Project Category:** Web-Based Smart Agriculture System

**Project Domain:** Agriculture & Technology

**Backend:** Python Flask

**Database:** PostgreSQL

**Repository:** https://github.com/adbalwarraj111/AgroSmart-

## 👨‍💻 Developer

**Developed by:** Rajeshwar Rajendrakumar Adbalwar

GitHub: [@adbalwarraj111](https://github.com/adbalwarraj111)

---

## 📜 License

No license has currently been specified for this repository.

---

<p align="center">
  🌾 <b>AgroSmart – Making Farming Smarter with Technology.</b>
</p>
