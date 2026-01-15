"""
GUI Module
Tkinter-based graphical user interface for the task manager.
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from models import Task
from storage import TaskStorage


class TaskManagerGUI:
    """Main GUI application for managing tasks."""
    
    def __init__(self, root):
        """
        Initialize the GUI application.
        
        Args:
            root: Tkinter root window
        """
        self.root = root
        self.root.title("Gestor de Tareas")
        self.root.geometry("800x600")
        self.root.configure(bg="#f0f0f0")
        
        # Initialize storage and tasks
        self.storage = TaskStorage()
        self.tasks = self.storage.load_tasks()
        self.current_filter = "all"  # all, pending, completed
        
        # Create GUI components
        self._create_header()
        self._create_filter_buttons()
        self._create_task_list()
        self._create_control_buttons()
        self._create_status_bar()
        
        # Load tasks into the list
        self.refresh_task_list()
    
    def _create_header(self):
        """Create the header section with title."""
        header_frame = tk.Frame(self.root, bg="#2c3e50", height=60)
        header_frame.pack(fill=tk.X, padx=0, pady=0)
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(
            header_frame,
            text="📋 Gestor de Tareas",
            font=("Segoe UI", 20, "bold"),
            bg="#2c3e50",
            fg="white"
        )
        title_label.pack(pady=15)
    
    def _create_filter_buttons(self):
        """Create filter buttons for task status."""
        filter_frame = tk.Frame(self.root, bg="#ecf0f1", height=50)
        filter_frame.pack(fill=tk.X, padx=10, pady=(10, 5))
        filter_frame.pack_propagate(False)
        
        tk.Label(
            filter_frame,
            text="Filtrar:",
            font=("Segoe UI", 10, "bold"),
            bg="#ecf0f1"
        ).pack(side=tk.LEFT, padx=(10, 15))
        
        # Filter buttons
        self.btn_all = tk.Button(
            filter_frame,
            text="Todas",
            font=("Segoe UI", 9),
            bg="#3498db",
            fg="white",
            relief=tk.RAISED,
            width=12,
            command=lambda: self.set_filter("all")
        )
        self.btn_all.pack(side=tk.LEFT, padx=5)
        
        self.btn_pending = tk.Button(
            filter_frame,
            text="Pendientes",
            font=("Segoe UI", 9),
            bg="#95a5a6",
            fg="white",
            relief=tk.FLAT,
            width=12,
            command=lambda: self.set_filter("pending")
        )
        self.btn_pending.pack(side=tk.LEFT, padx=5)
        
        self.btn_completed = tk.Button(
            filter_frame,
            text="Completadas",
            font=("Segoe UI", 9),
            bg="#95a5a6",
            fg="white",
            relief=tk.FLAT,
            width=12,
            command=lambda: self.set_filter("completed")
        )
        self.btn_completed.pack(side=tk.LEFT, padx=5)
    
    def _create_task_list(self):
        """Create the task list display area."""
        list_frame = tk.Frame(self.root, bg="#f0f0f0")
        list_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # Create Treeview with scrollbar
        tree_scroll = tk.Scrollbar(list_frame)
        tree_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.task_tree = ttk.Treeview(
            list_frame,
            columns=("Title", "Description", "Status", "Created"),
            show="headings",
            yscrollcommand=tree_scroll.set,
            height=15
        )
        
        # Configure scrollbar
        tree_scroll.config(command=self.task_tree.yview)
        
        # Define columns
        self.task_tree.heading("Title", text="Título")
        self.task_tree.heading("Description", text="Descripción")
        self.task_tree.heading("Status", text="Estado")
        self.task_tree.heading("Created", text="Creado")
        
        # Configure column widths
        self.task_tree.column("Title", width=200)
        self.task_tree.column("Description", width=300)
        self.task_tree.column("Status", width=100)
        self.task_tree.column("Created", width=150)
        
        # Configure tags for styling
        self.task_tree.tag_configure("completed", foreground="#27ae60", font=("Segoe UI", 9))
        self.task_tree.tag_configure("pending", foreground="#e74c3c", font=("Segoe UI", 9))
        
        self.task_tree.pack(fill=tk.BOTH, expand=True)
        
        # Bind double-click to edit
        self.task_tree.bind("<Double-1>", lambda e: self.edit_task())
    
    def _create_control_buttons(self):
        """Create control buttons for task operations."""
        button_frame = tk.Frame(self.root, bg="#f0f0f0", height=60)
        button_frame.pack(fill=tk.X, padx=10, pady=(5, 10))
        button_frame.pack_propagate(False)
        
        # Add button
        tk.Button(
            button_frame,
            text="➕ Agregar Tarea",
            font=("Segoe UI", 10, "bold"),
            bg="#27ae60",
            fg="white",
            width=15,
            height=2,
            command=self.add_task
        ).pack(side=tk.LEFT, padx=5)
        
        # Edit button
        tk.Button(
            button_frame,
            text="✏️ Editar",
            font=("Segoe UI", 10),
            bg="#f39c12",
            fg="white",
            width=12,
            height=2,
            command=self.edit_task
        ).pack(side=tk.LEFT, padx=5)
        
        # Toggle status button
        tk.Button(
            button_frame,
            text="✓ Cambiar Estado",
            font=("Segoe UI", 10),
            bg="#3498db",
            fg="white",
            width=15,
            height=2,
            command=self.toggle_task_status
        ).pack(side=tk.LEFT, padx=5)
        
        # Delete button
        tk.Button(
            button_frame,
            text="🗑️ Eliminar",
            font=("Segoe UI", 10),
            bg="#e74c3c",
            fg="white",
            width=12,
            height=2,
            command=self.delete_task
        ).pack(side=tk.LEFT, padx=5)
    
    def _create_status_bar(self):
        """Create status bar at the bottom."""
        self.status_bar = tk.Label(
            self.root,
            text=f"Total de tareas: 0",
            font=("Segoe UI", 9),
            bg="#34495e",
            fg="white",
            anchor=tk.W,
            padx=10
        )
        self.status_bar.pack(fill=tk.X, side=tk.BOTTOM)
    
    def set_filter(self, filter_type):
        """
        Set the current filter and refresh the task list.
        
        Args:
            filter_type (str): 'all', 'pending', or 'completed'
        """
        self.current_filter = filter_type
        
        # Update button styles
        for btn in [self.btn_all, self.btn_pending, self.btn_completed]:
            btn.config(bg="#95a5a6", relief=tk.FLAT)
        
        if filter_type == "all":
            self.btn_all.config(bg="#3498db", relief=tk.RAISED)
        elif filter_type == "pending":
            self.btn_pending.config(bg="#e74c3c", relief=tk.RAISED)
        else:
            self.btn_completed.config(bg="#27ae60", relief=tk.RAISED)
        
        self.refresh_task_list()
    
    def get_filtered_tasks(self):
        """
        Get tasks based on current filter.
        
        Returns:
            list[Task]: Filtered list of tasks
        """
        if self.current_filter == "all":
            return self.tasks
        elif self.current_filter == "pending":
            return [t for t in self.tasks if t.status == "pending"]
        else:
            return [t for t in self.tasks if t.status == "completed"]
    
    def refresh_task_list(self):
        """Refresh the task list display."""
        # Clear current items
        for item in self.task_tree.get_children():
            self.task_tree.delete(item)
        
        # Get filtered tasks
        filtered_tasks = self.get_filtered_tasks()
        
        # Add tasks to tree
        for task in filtered_tasks:
            status_text = "✓ Completada" if task.is_completed() else "○ Pendiente"
            tag = "completed" if task.is_completed() else "pending"
            
            self.task_tree.insert(
                "",
                tk.END,
                values=(task.title, task.description, status_text, task.created_at),
                tags=(tag, task.id)
            )
        
        # Update status bar
        total = len(self.tasks)
        pending = len([t for t in self.tasks if t.status == "pending"])
        completed = len([t for t in self.tasks if t.status == "completed"])
        self.status_bar.config(
            text=f"Total: {total} | Pendientes: {pending} | Completadas: {completed}"
        )
    
    def get_selected_task(self):
        """
        Get the currently selected task.
        
        Returns:
            Task or None: Selected task object or None if nothing selected
        """
        selection = self.task_tree.selection()
        if not selection:
            return None
        
        # Get task ID from tags
        item = selection[0]
        tags = self.task_tree.item(item, "tags")
        task_id = tags[1] if len(tags) > 1 else None
        
        # Find task by ID
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None
    
    def add_task(self):
        """Open dialog to add a new task."""
        dialog = TaskDialog(self.root, "Agregar Tarea")
        if dialog.result:
            title, description = dialog.result
            new_task = Task(title, description)
            self.tasks.append(new_task)
            self.storage.save_tasks(self.tasks)
            self.refresh_task_list()
            messagebox.showinfo("Éxito", "Tarea agregada correctamente")
    
    def edit_task(self):
        """Open dialog to edit the selected task."""
        task = self.get_selected_task()
        if not task:
            messagebox.showwarning("Advertencia", "Por favor selecciona una tarea")
            return
        
        dialog = TaskDialog(
            self.root,
            "Editar Tarea",
            initial_title=task.title,
            initial_description=task.description
        )
        
        if dialog.result:
            title, description = dialog.result
            task.title = title
            task.description = description
            self.storage.save_tasks(self.tasks)
            self.refresh_task_list()
            messagebox.showinfo("Éxito", "Tarea actualizada correctamente")
    
    def toggle_task_status(self):
        """Toggle the status of the selected task."""
        task = self.get_selected_task()
        if not task:
            messagebox.showwarning("Advertencia", "Por favor selecciona una tarea")
            return
        
        task.toggle_status()
        self.storage.save_tasks(self.tasks)
        self.refresh_task_list()
        
        status_msg = "completada" if task.is_completed() else "pendiente"
        messagebox.showinfo("Éxito", f"Tarea marcada como {status_msg}")
    
    def delete_task(self):
        """Delete the selected task after confirmation."""
        task = self.get_selected_task()
        if not task:
            messagebox.showwarning("Advertencia", "Por favor selecciona una tarea")
            return
        
        confirm = messagebox.askyesno(
            "Confirmar Eliminación",
            f"¿Estás seguro de que quieres eliminar la tarea '{task.title}'?"
        )
        
        if confirm:
            self.tasks.remove(task)
            self.storage.save_tasks(self.tasks)
            self.refresh_task_list()
            messagebox.showinfo("Éxito", "Tarea eliminada correctamente")


class TaskDialog:
    """Dialog window for adding/editing tasks."""
    
    def __init__(self, parent, title, initial_title="", initial_description=""):
        """
        Initialize the task dialog.
        
        Args:
            parent: Parent window
            title (str): Dialog title
            initial_title (str): Initial value for title field
            initial_description (str): Initial value for description field
        """
        self.result = None
        
        # Create dialog window
        self.dialog = tk.Toplevel(parent)
        self.dialog.title(title)
        self.dialog.geometry("500x300")
        self.dialog.configure(bg="#ecf0f1")
        self.dialog.transient(parent)
        self.dialog.grab_set()
        
        # Title field
        tk.Label(
            self.dialog,
            text="Título:",
            font=("Segoe UI", 10, "bold"),
            bg="#ecf0f1"
        ).pack(pady=(20, 5), padx=20, anchor=tk.W)
        
        self.title_entry = tk.Entry(
            self.dialog,
            font=("Segoe UI", 10),
            width=50
        )
        self.title_entry.insert(0, initial_title)
        self.title_entry.pack(pady=5, padx=20, fill=tk.X)
        self.title_entry.focus()
        
        # Description field
        tk.Label(
            self.dialog,
            text="Descripción:",
            font=("Segoe UI", 10, "bold"),
            bg="#ecf0f1"
        ).pack(pady=(15, 5), padx=20, anchor=tk.W)
        
        self.desc_text = scrolledtext.ScrolledText(
            self.dialog,
            font=("Segoe UI", 10),
            width=50,
            height=6,
            wrap=tk.WORD
        )
        self.desc_text.insert(1.0, initial_description)
        self.desc_text.pack(pady=5, padx=20, fill=tk.BOTH, expand=True)
        
        # Buttons
        button_frame = tk.Frame(self.dialog, bg="#ecf0f1")
        button_frame.pack(pady=15)
        
        tk.Button(
            button_frame,
            text="Guardar",
            font=("Segoe UI", 10, "bold"),
            bg="#27ae60",
            fg="white",
            width=12,
            command=self.save
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            button_frame,
            text="Cancelar",
            font=("Segoe UI", 10),
            bg="#95a5a6",
            fg="white",
            width=12,
            command=self.cancel
        ).pack(side=tk.LEFT, padx=5)
        
        # Bind Enter key to save
        self.dialog.bind("<Return>", lambda e: self.save())
        self.dialog.bind("<Escape>", lambda e: self.cancel())
        
        # Wait for dialog to close
        self.dialog.wait_window()
    
    def save(self):
        """Save the task data and close dialog."""
        title = self.title_entry.get().strip()
        description = self.desc_text.get(1.0, tk.END).strip()
        
        if not title:
            messagebox.showwarning("Advertencia", "El título no puede estar vacío")
            return
        
        self.result = (title, description)
        self.dialog.destroy()
    
    def cancel(self):
        """Cancel and close the dialog."""
        self.dialog.destroy()
