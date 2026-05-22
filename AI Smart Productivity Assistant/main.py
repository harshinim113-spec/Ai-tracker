import sys
import os
import json
import csv
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
    QLabel, QPushButton, QLineEdit, QFrame, QStackedWidget, 
    QScrollArea, QTextEdit, QComboBox, QDateEdit, QCheckBox, 
    QProgressBar, QFileDialog
)
from PyQt6.QtCore import Qt, QSize, QDate, QTimer
from PyQt6.QtGui import QFont, QIcon, QColor, QPainter, QBrush

# For Analytics Charts
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import matplotlib.pyplot as plt

from database import Database
from ai_engine import AIEngine
from styles import STYLESHEET

class TaskCard(QFrame):
    def __init__(self, task_data, on_delete, on_complete, on_subtask_change):
        super().__init__()
        self.setObjectName("TaskCard")
        # id, task, priority, category, due_date, status, created, subtask_data
        self.task_id = task_data[0]
        self.task_text = task_data[1]
        self.priority = task_data[2]
        self.category = task_data[3]
        self.due_date = task_data[4]
        self.status = task_data[5]
        self.subtasks = json.loads(task_data[7]) if len(task_data) > 7 else []

        layout = QHBoxLayout()
        
        # 1. Complete Checkbox
        self.check = QCheckBox()
        self.check.setChecked(self.status == 'Completed')
        self.check.stateChanged.connect(lambda state: on_complete(self.task_id) if state == 2 else None)
        layout.addWidget(self.check)
        
        # 2. Info side
        info_layout = QVBoxLayout()
        header_layout = QHBoxLayout()
        self.title_label = QLabel(self.task_text)
        self.title_label.setObjectName("TaskTitle")
        if self.status == 'Completed':
            self.title_label.setStyleSheet("text-decoration: line-through; color: #94a3b8;")
        header_layout.addWidget(self.title_label)
        
        cat_label = QLabel(self.category)
        cat_label.setObjectName("TaskCategory")
        header_layout.addWidget(cat_label)
        header_layout.addStretch()
        info_layout.addLayout(header_layout)
        
        # Progress Bar
        self.prog_bar = QProgressBar()
        self.prog_bar.setFixedHeight(6)
        self.prog_bar.setTextVisible(False)
        self.prog_bar.setStyleSheet("QProgressBar { background: #f1f5f9; border: none; border-radius: 3px; } QProgressBar::chunk { background: #3b82f6; border-radius: 3px; }")
        self.update_progress()
        info_layout.addWidget(self.prog_bar)
        
        meta_layout = QHBoxLayout()
        priority_label = QLabel(self.priority)
        priority_label.setObjectName("TaskPriority")
        priority_label.setProperty("class", f"Priority{self.priority}")
        date_label = QLabel(f"📅 {self.due_date}" if self.due_date else "")
        date_label.setStyleSheet("color: #64748b; font-size: 11px;")
        meta_layout.addWidget(priority_label)
        meta_layout.addWidget(date_label)
        meta_layout.addStretch()
        info_layout.addLayout(meta_layout)
        
        layout.addLayout(info_layout)
        layout.addStretch()
        
        delete_btn = QPushButton("✕")
        delete_btn.setFixedSize(32, 32)
        delete_btn.setStyleSheet("background: transparent; color: #94a3b8; border: none; font-size: 18px;")
        delete_btn.clicked.connect(lambda: on_delete(self.task_id))
        layout.addWidget(delete_btn)
        
        self.setLayout(layout)

    def update_progress(self):
        if not self.subtasks:
            self.prog_bar.setValue(100 if self.status == 'Completed' else 0)
            return
        completed_count = sum(1 for s in self.subtasks if s.get('done', False))
        self.prog_bar.setValue(int((completed_count / len(self.subtasks)) * 100))

class AIPROApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.db = Database()
        self.ai = AIEngine()
        self.current_task_id = None
        
        self.setWindowTitle("AI Smart Productivity Assistant")
        self.resize(1400, 950)
        self.setStyleSheet(STYLESHEET)
        self.init_ui()
        
    def init_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # 1. Sidebar
        self.sidebar = QFrame(); self.sidebar.setObjectName("Sidebar")
        sidebar_layout = QVBoxLayout(self.sidebar)
        title = QLabel("ELITE ASSISTANT"); title.setObjectName("SidebarTitle")
        sidebar_layout.addWidget(title)
        
        self.nav_btns = []
        nav_items = [("Dashboard", self.show_dashboard), ("My Tasks", self.show_tasks), 
                     ("Analytics", self.show_analytics), ("Consultant", self.show_ai_chat)]
        
        for name, func in nav_items:
            btn = QPushButton(name); btn.setObjectName("NavBtn")
            btn.clicked.connect(func); btn.clicked.connect(lambda checked, b=btn: self.update_nav_style(b))
            sidebar_layout.addWidget(btn); self.nav_btns.append(btn)
            
        sidebar_layout.addStretch()
        export_btn = QPushButton("📤 EXPORT CSV"); export_btn.setObjectName("NavBtn"); export_btn.clicked.connect(self.export_tasks); sidebar_layout.addWidget(export_btn)
        main_layout.addWidget(self.sidebar)
        
        # 2. Content Stack
        self.stack = QStackedWidget(); self.stack.setObjectName("ContentArea")
        main_layout.addWidget(self.stack)
        self.dashboard_page = self.create_dashboard()
        self.tasks_page = self.create_tasks_view()
        self.analytics_page = self.create_analytics_view()
        self.ai_chat_page = self.create_ai_chat_view()
        self.stack.addWidget(self.dashboard_page); self.stack.addWidget(self.tasks_page)
        self.stack.addWidget(self.analytics_page); self.stack.addWidget(self.ai_chat_page)
        
        # 3. Suggestions
        self.suggestion_panel = QFrame(); self.suggestion_panel.setObjectName("SuggestionsPanel")
        sugg_layout = QVBoxLayout(self.suggestion_panel)
        sugg_header = QLabel("STRATEGIC INSIGHTS"); sugg_header.setObjectName("SuggestionTitle")
        sugg_layout.addWidget(sugg_header)
        sugg_scroll = QScrollArea(); sugg_scroll.setWidgetResizable(True); sugg_scroll.setFrameShape(QFrame.Shape.NoFrame); sugg_scroll.setStyleSheet("background: transparent;")
        sugg_container = QWidget(); self.sugg_content = QVBoxLayout(sugg_container); self.sugg_content.setAlignment(Qt.AlignmentFlag.AlignTop)
        sugg_scroll.setWidget(sugg_container); sugg_layout.addWidget(sugg_scroll)
        main_layout.addWidget(self.suggestion_panel)
        
        self.update_nav_style(self.nav_btns[0]); self.show_dashboard()

    def update_nav_style(self, active_btn):
        for btn in self.nav_btns: btn.setProperty("active", "false"); btn.setStyle(btn.style())
        active_btn.setProperty("active", "true"); active_btn.setStyle(active_btn.style())

    def clear_layout(self, layout):
        while layout.count():
            item = layout.takeAt(0); widget = item.widget()
            if widget: widget.deleteLater()

    # --- Dash ---
    def create_dashboard(self):
        page_container = QScrollArea()
        page_container.setWidgetResizable(True)
        page_container.setFrameShape(QFrame.Shape.NoFrame)
        page_container.setStyleSheet("background-color: #f8fafc;")
        
        page = QWidget(); layout = QVBoxLayout(page); layout.setContentsMargins(50, 40, 50, 40)
        title = QLabel("Elite Command Center"); title.setObjectName("PageTitle"); layout.addWidget(title)
        
        # 1. Entry Form
        form = QFrame(); form.setObjectName("StatCard")
        f_lay = QVBoxLayout(form); f_lay.addWidget(QLabel("DEPLOY STRATEGIC OBJECTIVE", styleSheet="color: #2563eb; font-weight: 800; font-size: 11px;"))
        self.task_input = QLineEdit(); self.task_input.setPlaceholderText("Describe your task...")
        f_lay.addWidget(self.task_input)
        m_row = QHBoxLayout(); self.cat_combo = QComboBox(); self.cat_combo.addItems(["General", "Work", "Personal", "Study", "Finance"])
        self.date_input = QDateEdit(); self.date_input.setCalendarPopup(True); self.date_input.setDate(QDate.currentDate())
        m_row.addWidget(QLabel("Category:", styleSheet="color: #0f172a;")); m_row.addWidget(self.cat_combo)
        m_row.addWidget(QLabel("Deadline:", styleSheet="color: #0f172a;")); m_row.addWidget(self.date_input)
        f_lay.addLayout(m_row); add_btn = QPushButton("INITIATE"); add_btn.setObjectName("PrimaryBtn"); add_btn.clicked.connect(self.handle_add_task); f_lay.addWidget(add_btn)
        layout.addWidget(form); layout.addSpacing(30)
        
        # 2. Stats
        stats_row = QHBoxLayout()
        self.total_card = self.create_stat_card("Active Session", "0")
        self.pending_card = self.create_stat_card("Efficiency", "0%")
        self.score_card = self.create_stat_card("Elite Score", "0")
        stats_row.addWidget(self.total_card); stats_row.addWidget(self.pending_card); stats_row.addWidget(self.score_card)
        layout.addLayout(stats_row); layout.addSpacing(30)
        
        # 3. Split Row (Timer + Matrix)
        split = QHBoxLayout()
        timer_card = QFrame(); timer_card.setObjectName("StatCard")
        timer_card.setMinimumSize(450, 400)
        timer_lay = QVBoxLayout(timer_card); timer_lay.setContentsMargins(30, 30, 30, 30)
        timer_lay.addWidget(QLabel("ELITE FOCUS TIMER", styleSheet="color: #2563eb; font-weight: 800; font-size: 14px;"), alignment=Qt.AlignmentFlag.AlignCenter)
        self.timer_label = QLabel("25:00"); self.timer_label.setStyleSheet("color: #0f172a; font-size: 100px; font-weight: 900; margin: 20px;")
        timer_lay.addWidget(self.timer_label, alignment=Qt.AlignmentFlag.AlignCenter)
        t_btns = QHBoxLayout(); self.start_timer_btn = QPushButton("START"); self.start_timer_btn.setFixedSize(140, 50); self.start_timer_btn.setObjectName("PrimaryBtn"); self.start_timer_btn.clicked.connect(self.toggle_timer)
        t_res = QPushButton("RESET"); t_res.setFixedSize(100, 50); t_res.setStyleSheet("color: #64748b; font-weight: bold; background: #f1f5f9; border-radius: 10px;"); t_res.clicked.connect(self.reset_timer)
        t_btns.addStretch(); t_btns.addWidget(self.start_timer_btn); t_btns.addWidget(t_res); t_btns.addStretch(); timer_lay.addLayout(t_btns); timer_lay.addStretch(); split.addWidget(timer_card)
        
        matrix_c = QVBoxLayout()
        matrix_c.addWidget(QLabel("STRATEGIC MATRIX", styleSheet="color: #0f172a; font-weight: 800; font-size: 11px;"))
        self.dash_tasks_container = QWidget()
        self.dash_tasks_layout = QVBoxLayout(self.dash_tasks_container)
        self.dash_tasks_layout.setContentsMargins(0, 0, 0, 0)
        self.dash_tasks_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        matrix_c.addWidget(self.dash_tasks_container)
        split.addLayout(matrix_c, 1)
        
        layout.addLayout(split); layout.addStretch()
        page_container.setWidget(page)
        return page_container

    def create_stat_card(self, lab, val):
        c = QFrame(); c.setObjectName("StatCard"); l = QVBoxLayout(c)
        v = QLabel(val); v.setObjectName("StatValue"); la = QLabel(lab); la.setObjectName("StatLabel")
        l.addWidget(v); l.addWidget(la); c.value_label = v; return c

    def create_tasks_view(self):
        page = QWidget(); layout = QVBoxLayout(page); layout.setContentsMargins(50, 50, 50, 50)
        h = QHBoxLayout(); t = QLabel("Task Matrix"); t.setObjectName("PageTitle"); h.addWidget(t)
        self.search_input = QLineEdit(); self.search_input.setPlaceholderText("🔍 Search..."); self.search_input.setFixedWidth(250); self.search_input.textChanged.connect(self.refresh_tasks)
        h.addWidget(self.search_input); layout.addLayout(h)
        s = QScrollArea(); s.setWidgetResizable(True); s.setFrameShape(QFrame.Shape.NoFrame)
        self.tasks_container = QWidget(); self.tasks_layout = QVBoxLayout(self.tasks_container); self.tasks_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        s.setWidget(self.tasks_container); layout.addWidget(s); return page

    def create_analytics_view(self):
        page = QWidget(); layout = QVBoxLayout(page); layout.setContentsMargins(50, 50, 50, 50)
        layout.addWidget(QLabel("Execution Analytics", objectName="PageTitle"))
        self.chart_canvas = FigureCanvas(Figure(figsize=(6, 4), facecolor='#f8fafc')); layout.addWidget(self.chart_canvas)
        layout.addSpacing(30); layout.addWidget(QLabel("ACTIVITY INTENSITY", styleSheet="color: #0f172a; font-weight: 800; font-size: 11px;"))
        self.heatmap_canvas = FigureCanvas(Figure(figsize=(6, 2), facecolor='#f8fafc')); layout.addWidget(self.heatmap_canvas)
        layout.addStretch(); return page

    def create_ai_chat_view(self):
        page = QWidget(); layout = QVBoxLayout(page); layout.setContentsMargins(50, 20, 50, 50)
        h = QHBoxLayout(); h.addWidget(QLabel("AI Strategy Consultant", objectName="PageTitle")); cl = QPushButton("🗑️ CLEAR"); cl.setStyleSheet("color: #dc2626; font-weight: bold; background: transparent;"); cl.clicked.connect(lambda: self.chat_display.clear()); h.addStretch(); h.addWidget(cl); layout.addLayout(h)
        self.chat_display = QTextEdit(); self.chat_display.setReadOnly(True); self.chat_display.setStyleSheet("background: #ffffff; border: 1px solid #e2e8f0; color: #1e293b; padding: 15px; border-radius: 12px;")
        layout.addWidget(self.chat_display)
        qr = QHBoxLayout(); rps = ["Focus Plan", "Dev Roadmap", "Daily Review", "Performance Boost"]
        for r in rps:
            b = QPushButton(r); b.setStyleSheet("background: #f1f5f9; color: #1e293b; border: 1px solid #e2e8f0; padding: 5px 12px; border-radius: 8px; font-size: 11px;"); b.clicked.connect(lambda ch, t=r: self.chat_input.setText(t)); qr.addWidget(b)
        qr.addStretch(); layout.addLayout(qr)
        ci = QHBoxLayout(); self.chat_input = QLineEdit(); self.chat_input.setPlaceholderText("Query consultant..."); self.chat_input.returnPressed.connect(self.handle_chat); sb = QPushButton("SEND"); sb.setObjectName("PrimaryBtn"); sb.clicked.connect(self.handle_chat); ci.addWidget(self.chat_input); ci.addWidget(sb); layout.addLayout(ci); return page

    # --- Actions ---
    def handle_add_task(self):
        txt = self.task_input.text().strip()
        if not txt: return
        p = self.ai.detect_priority(txt); c = self.cat_combo.currentText()
        if c == "General": c = self.ai.detect_category(txt)
        d = self.date_input.date().toString("yyyy-MM-dd")
        raw = self.ai.get_suggestions(txt); subs = [{"text": s.replace("• ", ""), "done": False} for s in raw if "• " in s]
        self.db.add_task(txt, p, c, d, json.dumps(subs))
        self.task_input.clear(); self.refresh_tasks(); self.update_dashboard_stats(); self.update_suggestions(txt, subs, -1)

    def update_suggestions(self, txt, subs, t_id):
        self.clear_layout(self.sugg_content); self.current_task_id = t_id
        t = QLabel("ROADMAP STRATEGY"); t.setStyleSheet("color: #0f172a; font-weight: 800; font-size: 13px;"); self.sugg_content.addWidget(t)
        for i, s in enumerate(subs):
            cb = QCheckBox(s['text']); cb.setChecked(s['done'])
            cb.setStyleSheet("QCheckBox { color: #1e293b; padding: 5px; font-size: 13px; } QCheckBox::indicator { width: 18px; height: 18px; border: 2px solid #cbd5e1; border-radius: 4px; } QCheckBox::indicator:checked { background: #2563eb; } QCheckBox:checked { color: #94a3b8; text-decoration: line-through; }")
            cb.stateChanged.connect(lambda st, idx=i: self.handle_subtask_toggle(idx, st))
            self.sugg_content.addWidget(cb)

    def handle_subtask_toggle(self, idx, state):
        if self.current_task_id == -1: return
        tasks = self.db.get_tasks(); task = next((t for t in tasks if t[0] == self.current_task_id), None)
        if not task: return
        subs = json.loads(task[7]); subs[idx]['done'] = (state == 2)
        self.db.cursor.execute("UPDATE tasks SET subtask_data = ? WHERE id = ?", (json.dumps(subs), self.current_task_id)); self.db.conn.commit(); self.refresh_tasks()

    def refresh_tasks(self):
        self.clear_layout(self.tasks_layout); q = self.search_input.text().lower()
        tasks = self.db.get_tasks()
        for t in tasks:
            if q and q not in t[1].lower() and q not in t[3].lower(): continue
            card = TaskCard(t, self.handle_delete_task, self.handle_complete_task, self.handle_subtask_toggle)
            self.tasks_layout.addWidget(card)

    def handle_delete_task(self, id): self.db.delete_task(id); self.refresh_tasks(); self.update_dashboard_stats()
    def handle_complete_task(self, id): self.db.update_task_status(id, 'Completed'); self.refresh_tasks(); self.update_dashboard_stats()
    def update_dashboard_stats(self):
        s = self.db.get_stats(); p = s.get('Pending', 0); c = s.get('Completed', 0); t = p + c
        self.total_card.value_label.setText(str(p))
        sc = int(c/t*100) if t > 0 else 0
        self.pending_card.value_label.setText(f"{sc}%"); self.score_card.value_label.setText(str(sc*15))
        self.clear_layout(self.dash_tasks_layout)
        tasks = self.db.get_tasks()
        for t in tasks[:5]:
            card = TaskCard(t, self.handle_delete_task, self.handle_complete_task, self.handle_subtask_toggle)
            self.dash_tasks_layout.addWidget(card)

    def export_tasks(self):
        path, _ = QFileDialog.getSaveFileName(self, "Export", "", "CSV Files (*.csv)")
        if path:
            tasks = self.db.get_tasks()
            with open(path, 'w', newline='') as f:
                writer = csv.writer(f); writer.writerow(["ID", "Task", "Priority", "Category", "Due Date", "Status"])
                for r in tasks: writer.writerow(r[:6])

    def toggle_timer(self): self.stop_timer() if hasattr(self, 'timer_running') and self.timer_running else self.start_timer()
    def start_timer(self):
        if not hasattr(self, 'timer'): self.timer = QTimer(); self.timer.timeout.connect(self.update_timer); self.time_left = 25*60
        self.timer_running = True; self.timer.start(1000); self.start_timer_btn.setText("STOP")
    def stop_timer(self): self.timer_running = False; self.timer.stop(); self.start_timer_btn.setText("GO")
    def reset_timer(self): self.stop_timer(); self.time_left = 25*60; self.timer_label.setText("25:00")
    def update_timer(self):
        if self.time_left > 0:
            self.time_left -= 1; m = self.time_left//60; s = self.time_left%60; self.timer_label.setText(f"{m:02d}:{s:02d}")
        else: self.stop_timer(); self.timer_label.setText("DONE")

    def handle_chat(self):
        q = self.chat_input.text()
        if not q: return
        self.chat_display.append(f"<div style='margin-bottom: 10px;'><b style='color: #2563eb;'>USER:</b> {q}</div>")
        res = self.ai.get_chat_response(q)
        self.chat_display.append(f"<div style='margin-bottom: 20px; border-left: 2px solid #2563eb; padding-left: 10px;'><b style='color: #0f172a;'>CONSULTANT:</b><br>{res}</div>")
        self.chat_input.clear(); self.chat_display.verticalScrollBar().setValue(self.chat_display.verticalScrollBar().maximum())

    def show_dashboard(self): self.update_dashboard_stats(); self.stack.setCurrentWidget(self.dashboard_page)
    def show_tasks(self): self.refresh_tasks(); self.stack.setCurrentWidget(self.tasks_page)
    def show_analytics(self):
        s = self.db.get_stats(); p = s.get('Pending', 0); c = s.get('Completed', 0)
        self.chart_canvas.figure.clear(); ax = self.chart_canvas.figure.add_subplot(111)
        if p or c: ax.pie([p, c], labels=['Pending', 'Completed'], colors=['#2563eb', '#cbd5e1'], autopct='%1.1f%%', textprops={'color':"#0f172a"})
        self.chart_canvas.draw()
        self.heatmap_canvas.figure.clear(); ax2 = self.heatmap_canvas.figure.add_subplot(111)
        # Safe grid generation without numpy
        data = [[(i + (i*j)) % 10 for i in range(15)] for j in range(1)]
        ax2.imshow(data, cmap='Blues'); ax2.axis('off'); self.heatmap_canvas.draw()
        self.stack.setCurrentWidget(self.analytics_page)
    def show_ai_chat(self): self.stack.setCurrentWidget(self.ai_chat_page)

if __name__ == "__main__":
    app = QApplication(sys.argv); window = AIPROApp(); window.show(); sys.exit(app.exec())
