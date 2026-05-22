STYLESHEET = """
    QMainWindow {
        background-color: #f8fafc;
    }
    
    #Sidebar {
        background-color: #ffffff;
        border-right: 1px solid #e2e8f0;
        min-width: 260px;
    }
    
    #SidebarTitle {
        color: #1e293b;
        font-size: 20px;
        font-weight: 800;
        padding: 30px 20px;
        letter-spacing: 1px;
    }
    
    #NavBtn {
        background: transparent;
        color: #64748b;
        text-align: left;
        padding: 12px 25px;
        font-size: 14px;
        font-weight: 600;
        border: none;
        border-radius: 0px;
    }
    
    #NavBtn:hover {
        background-color: #f1f5f9;
        color: #0f172a;
    }
    
    #NavBtn[active="true"] {
        background-color: #eff6ff;
        color: #2563eb;
        border-right: 4px solid #2563eb;
    }
    
    #ContentArea {
        background-color: #f8fafc;
    }
    
    #PageTitle {
        color: #0f172a;
        font-size: 28px;
        font-weight: 800;
        margin-bottom: 20px;
    }
    
    #StatCard {
        background-color: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 16px;
        padding: 20px;
    }
    
    #StatValue {
        color: #2563eb;
        font-size: 32px;
        font-weight: 800;
    }
    
    #StatLabel {
        color: #64748b;
        font-size: 13px;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    
    QLineEdit, QComboBox, QDateEdit {
        background-color: #ffffff;
        border: 2px solid #e2e8f0;
        border-radius: 10px;
        padding: 10px 15px;
        color: #1e293b;
        font-size: 14px;
    }
    
    QLineEdit:focus, QComboBox:focus, QDateEdit:focus {
        border: 2px solid #3b82f6;
    }
    
    #PrimaryBtn {
        background-color: #00d2ff;
        color: #000000;
        border: 2px solid #00dcff;
        border-radius: 12px;
        padding: 15px;
        font-size: 16px;
        font-weight: 900;
        letter-spacing: 1px;
    }
    
    #PrimaryBtn:hover {
        background-color: #00eaff;
        border: 2px solid #00f2ff;
    }
    
    #SuggestionsPanel {
        background-color: #ffffff;
        border-left: 1px solid #e2e8f0;
        min-width: 320px;
        padding: 20px;
    }
    
    #SuggestionTitle {
        color: #0f172a;
        font-size: 16px;
        font-weight: 800;
        margin-bottom: 20px;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    #TaskCard {
        background-color: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 12px;
        margin-bottom: 10px;
        padding: 5px;
    }
    
    #TaskTitle {
        color: #1e293b;
        font-size: 15px;
        font-weight: 700;
    }
    
    #TaskCategory {
        color: #000000;
        background-color: #00f2ff;
        padding: 5px 12px;
        border-radius: 8px;
        font-size: 12px;
        font-weight: 900;
        text-transform: uppercase;
    }
    
    #TaskPriority {
        font-size: 11px;
        font-weight: 900;
        padding: 4px 10px;
        border-radius: 6px;
        text-transform: uppercase;
        border: 1px solid rgba(0,0,0,0.1);
    }
    
    .PriorityHigh { background-color: #fee2e2; color: #dc2626; }
    .PriorityMedium { background-color: #fef3c7; color: #d97706; }
    .PriorityLow { background-color: #dcfce7; color: #16a34a; }
    
    QScrollBar:vertical {
        border: none;
        background: #f8fafc;
        width: 8px;
        margin: 0px;
    }
    
    QScrollBar::handle:vertical {
        background: #cbd5e1;
        min-height: 20px;
        border-radius: 4px;
    }
    
    QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
        height: 0px;
    }
"""
