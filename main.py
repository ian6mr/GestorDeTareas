"""
Task Manager Application - Main Entry Point
Aplicación de escritorio para gestionar tareas con interfaz gráfica.
"""

import tkinter as tk
from gui import TaskManagerGUI


def main():
    """Initialize and run the task manager application."""
    # Create main window
    root = tk.Tk()
    
    # Set window icon (optional - will use default if not set)
    try:
        root.iconbitmap("icon.ico")
    except:
        pass  # Icon file not found, use default
    
    # Create and run application
    app = TaskManagerGUI(root)
    
    # Center window on screen
    root.update_idletasks()
    width = root.winfo_width()
    height = root.winfo_height()
    x = (root.winfo_screenwidth() // 2) - (width // 2)
    y = (root.winfo_screenheight() // 2) - (height // 2)
    root.geometry(f"{width}x{height}+{x}+{y}")
    
    # Start main loop
    root.mainloop()


if __name__ == "__main__":
    main()
