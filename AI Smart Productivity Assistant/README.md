# AI Smart Productivity Assistant

An advanced, modern desktop application for professional task management powered by AI-driven suggestions and priority detection.

## 🚀 Features

- **Modern Dark Interface**: Professional card-based layout with a sleek sidebar navigation.
- **AI Smart Suggestions**: Automatically breaks down complex tasks into actionable steps.
- **Smart Priority Detection**: Keywords like "urgent", "exam", or "deadline" trigger automatic High-Priority status.
- **Task Management**: Full CRUD capabilities for adding, marking as complete, and deleting tasks.
- **Analytics Dashboard**: Real-time productivity score and task tracking.
- **AI Chat Assistant**: Interactive section to help you plan your day and manage workload.
- **Local SQLite Database**: All your data stays secure on your machine.

## 🛠️ Tech Stack

- **Laguage**: Python 3.x
- **GUI Framework**: PyQt6
- **Database**: SQLite3
- **Styling**: QSS (Custom Dark Theme)
- **AI Engine**: Rule-based logic for instant responsiveness

## 📦 Installation

1. Ensure you have Python installed.
2. Install the required dependencies:
   ```bash
   pip install PyQt6 matplotlib
   ```
3. Run the application:
   ```bash
   python main.py
   ```

## 📂 Project Structure

- `main.py`: Entry point and UI logic.
- `database.py`: Handles all SQLite interactions.
- `ai_engine.py`: Contains the logic for suggestions and priority detection.
- `styles.py`: Defines the visual aesthetic of the app.
- `tasks.db`: Local database file (generated automatically).

## 💡 Usage Examples

- Type **"Complete Java project"** and see the AI break it down into development, testing, and documentation phases.
- Type **"Submit urgent report"** and watch the system automatically flag it as High Priority (Red).

---
Created by Antigravity AI Assistant.
