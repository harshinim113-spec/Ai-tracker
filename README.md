# 🧠 AI Smart Productivity Assistant

An advanced AI-powered desktop application that helps users manage tasks efficiently with smart prioritization, intelligent suggestions, and productivity analytics.

Built as a **final-year CSE project**, this system combines **AI logic, GUI design, and database management** into a modern productivity tool.

---

## 🚀 Features

### 🎨 Modern UI
- Beautiful **dark mode interface**
- Card-based task design
- Sidebar navigation (Dashboard, Tasks, Analytics, AI Assistant)
- Clean and user-friendly PyQt6 layout

---

### 🤖 AI Smart Suggestions
- Automatically analyzes tasks
- Breaks complex tasks into smaller steps
- Suggests actionable plans

**Example:**
- "Complete Java project"
  - Create modules
  - Implement logic
  - Test features
  - Write documentation

---

### ⚡ Smart Priority Detection
Automatically assigns priority based on keywords:

- 🔴 High → urgent, exam, deadline, submit  
- 🟡 Medium → study, project, assignment  
- 🟢 Low → watch, read, optional  

---

### 📋 Task Management
- Add tasks
- Edit tasks
- Delete tasks
- Mark as completed
- Real-time updates

---

### 📊 Analytics Dashboard
- Productivity score (0–100)
- Completed vs pending tasks
- Visual charts using Matplotlib
- Performance tracking

---

### 💬 AI Assistant Panel
- Suggests daily plans
- Helps organize workload
- Provides productivity tips

---

### 🗄️ Database Integration
- SQLite local database
- Fast and lightweight storage
- Secure offline data handling

---

## 🛠️ Tech Stack

- **Language:** Python 3.x  
- **GUI Framework:** PyQt6  
- **Database:** SQLite3  
- **Visualization:** Matplotlib  
- **AI Logic:** Rule-based NLP system  
- **Styling:** QSS (Dark Theme)

---

## 📂 Project Structure

```bash id="structure1"
AI-Smart-Productivity-Assistant/
│
├── main.py              # Entry point
├── database.py          # SQLite operations
├── ai_engine.py         # AI suggestion logic
├── ui_styles.py         # UI styling (dark theme)
├── tasks.db             # Database file (auto-created)
│
└── assets/              # Icons & images
