import tkinter as tk
from tkinter import filedialog, messagebox, ttk, scrolledtext
import os
import json
import threading
import time
import google.generativeai as genai

# --- ΡΥΘΜΙΣΕΙΣ ---
SETTINGS_FILE = "analyzer_settings.json"

# --- ΧΡΩΜΑΤΑ & ΣΤΥΛ ---
COLOR_BG = "#f4f6f9"       # Ανοιχτό γκρι-μπλε για φόντο
COLOR_PRIMARY = "#007bff"  # Μπλε για κύριες ενέργειες
COLOR_SUCCESS = "#28a745"  # Πράσινο για ανάλυση
COLOR_DANGER = "#dc3545"   # Κόκκινο για έξοδο
COLOR_TEXT = "#343a40"     # Σκούρο γκρι για κείμενο
FONT_MAIN = ("Segoe UI", 10)
FONT_BOLD = ("Segoe UI", 10, "bold")
FONT_HEADER = ("Segoe UI", 12, "bold")

class AnalyzerProcessor:
    def __init__(self, api_key):
        genai.configure(api_key=api_key)
        self.model = None
        self.chat_session = None
        self.uploaded_file = None

    def upload_and_prep_file(self, file_path):
        """Ανεβάζει το αρχείο και προετοιμάζει το μοντέλο"""
        try:
            print(f"Uploading {file_path}...")
            self.uploaded_file = genai.upload_file(path=file_path, display_name="Analyzer Call")
            
            print("Processing file on cloud...")
            while self.uploaded_file.state.name == "PROCESSING":
                time.sleep(2)
                self.uploaded_file = genai.get_file(self.uploaded_file.name)
            
            if self.uploaded_file.state.name == "FAILED":
                raise ValueError("Η επεξεργασία του αρχείου απέτυχε από την Google.")

            print(f"File processed. State: {self.uploaded_file.state.name}")

            print("Initializing Gemini 2.0 Flash...")
            self.model = genai.GenerativeModel(
                model_name="gemini-2.0-flash", 
                system_instruction="You are an expert document analyst. Your role is to analyze documents, extract key information, and answer questions accurately based on the document content."
            )
            
            self.chat_session = self.model.start_chat(
                history=[
                    {
                        "role": "user",
                        "parts": [self.uploaded_file, "Ανάλυσε αυτό το έγγραφο."]
                    },
                    {
                        "role": "model",
                        "parts": ["Έλαβα το αρχείο. Είμαι έτοιμος."]
                    }
                ]
            )
            return True
        except Exception as e:
            raise e

    def get_summary(self):
        prompt = """
        Analyze this document and provide a structured summary.
        Include:
        1. DOCUMENT TYPE & TITLE
        2. PURPOSE / MAIN TOPIC (2-3 sentences)
        3. KEY POINTS (bullet points)
        4. IMPORTANT DATES/DEADLINES (if any)
        5. ACTION ITEMS or REQUIREMENTS (if any)
        """
        response = self.chat_session.send_message(prompt)
        return response.text

    def ask_question(self, question):
        if not self.chat_session:
            return "Παρακαλώ φορτώστε πρώτα ένα αρχείο."
        try:
            response = self.chat_session.send_message(question)
            return response.text
        except Exception as e:
            return f"Σφάλμα κατά την επικοινωνία: {str(e)}"

    def cleanup(self):
        if self.uploaded_file:
            try:
                genai.delete_file(self.uploaded_file.name)
                print("File deleted from cloud.")
            except:
                pass

class AnalyzerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("pdf Analyzer (Gemini 2.0)")
        self.root.geometry("1000x800")
        self.root.configure(bg=COLOR_BG)
        
        self.api_key = tk.StringVar()
        self.file_path = tk.StringVar()
        self.processor = None
        
        # --- STYLES ---
        self.setup_styles()
        
        self.load_settings()
        self.setup_ui()

    def setup_styles(self):
        """Ρυθμίσεις εμφάνισης (Theme)"""
        style = ttk.Style()
        style.theme_use('clam') 
        
        # Frame Styles
        style.configure("TFrame", background=COLOR_BG)
        style.configure("TLabelframe", background=COLOR_BG, borderwidth=1)
        style.configure("TLabelframe.Label", background=COLOR_BG, foreground=COLOR_PRIMARY, font=FONT_BOLD)
        
        # Label Styles
        style.configure("TLabel", background=COLOR_BG, foreground=COLOR_TEXT, font=FONT_MAIN)
        style.configure("Header.TLabel", font=("Segoe UI", 16, "bold"), foreground=COLOR_PRIMARY)
        style.configure("Status.TLabel", font=("Segoe UI", 9), foreground="#6c757d", background="#e9ecef")

        # Button Styles
        style.configure("TButton", font=FONT_BOLD, padding=6)
        
        # Custom Button Colors
        style.configure("Action.TButton", background=COLOR_SUCCESS, foreground="white")
        style.map("Action.TButton", background=[("active", "#218838")]) 

        style.configure("Exit.TButton", background=COLOR_DANGER, foreground="white")
        style.map("Exit.TButton", background=[("active", "#c82333")]) 

    def setup_ui(self):
        # --- HEADER ---
        header_frame = ttk.Frame(self.root, padding="20 10 20 0")
        header_frame.pack(fill="x")
        ttk.Label(header_frame, text="pdf Analyzer", style="Header.TLabel").pack(side="left")
        ttk.Label(header_frame, text="Powered by Gemini 2.0 Flash", font=("Segoe UI", 10, "italic")).pack(side="right", pady=5)

        # --- SETTINGS & INPUTS (LabelFrame) ---
        input_frame = ttk.LabelFrame(self.root, text=" ⚙️ Ρυθμίσεις & Αρχείο ", padding="15")
        input_frame.pack(fill="x", padx=20, pady=15)

        # API Key Row
        row1 = ttk.Frame(input_frame)
        row1.pack(fill="x", pady=5)
        ttk.Label(row1, text="🔑 API Key:", width=12).pack(side="left")
        
        self.ent_api = ttk.Entry(row1, textvariable=self.api_key, show="*", font=("Consolas", 10))
        self.ent_api.pack(side="left", fill="x", expand=True, padx=5)
        
        # Context Menu for Paste
        self.context_menu = tk.Menu(self.root, tearoff=0)
        self.context_menu.add_command(label="Επικόλληση (Paste)", command=self.paste_from_clipboard)
        self.ent_api.bind("<Button-3>", self.show_popup) 

        # File Selection Row
        row2 = ttk.Frame(input_frame)
        row2.pack(fill="x", pady=10)
        ttk.Label(row2, text="📁 PDF Αρχείο:", width=12).pack(side="left")
        
        self.btn_file = ttk.Button(row2, text="Επιλογή Αρχείου", command=self.select_file)
        self.btn_file.pack(side="left", padx=5)
        
        self.lbl_file = ttk.Label(row2, text="Δεν επιλέχθηκε αρχείο", foreground="#6c757d", font=("Segoe UI", 10, "italic"))
        self.lbl_file.pack(side="left", padx=10)

        # Analyze Button 
        self.btn_analyze = ttk.Button(row2, text="🚀 Ανάλυση", style="Action.TButton", command=self.start_analysis)
        self.btn_analyze.pack(side="right")

        # --- MAIN CONTENT (NOTEBOOK) ---
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill="both", expand=True, padx=20, pady=5)

        # Tab 1: Summary
        self.tab_summary = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_summary, text="   📄 Περίληψη   ")
        
        self.txt_summary = scrolledtext.ScrolledText(self.tab_summary, font=("Segoe UI", 11), state="disabled", padx=10, pady=10, bg="white", relief="flat")
        self.txt_summary.pack(fill="both", expand=True, padx=2, pady=2)

        # Tab 2: Chat
        self.tab_chat = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_chat, text="   💬 Συζήτηση (Chat)   ")

        self.chat_history = scrolledtext.ScrolledText(self.tab_chat, state="disabled", font=("Segoe UI", 10), padx=10, pady=10, bg="white", relief="flat")
        self.chat_history.pack(fill="both", expand=True, padx=2, pady=2)
        
        # --- ΔΙΟΡΘΩΣΗ ΕΔΩ: lmargin -> lmargin1, lmargin2 ---
        self.chat_history.tag_config("user", foreground="#007bff", justify="right", rmargin=10)
        self.chat_history.tag_config("bot", foreground="#212529", justify="left", lmargin1=10, lmargin2=10)
        self.chat_history.tag_config("sep", foreground="#dee2e6", justify="center")
        # ----------------------------------------------------

        # Chat Input Area
        chat_input_frame = ttk.Frame(self.tab_chat, padding=5)
        chat_input_frame.pack(fill="x")
        
        self.entry_chat = ttk.Entry(chat_input_frame, font=("Segoe UI", 11))
        self.entry_chat.pack(side="left", fill="x", expand=True, padx=5)
        self.entry_chat.bind("<Return>", lambda e: self.send_chat_message())
        
        self.btn_send = ttk.Button(chat_input_frame, text="Αποστολή", command=self.send_chat_message)
        self.btn_send.pack(side="right")

        # --- FOOTER & STATUS ---
        footer_frame = ttk.Frame(self.root, padding=5)
        footer_frame.pack(fill="x", side="bottom")

        # Status Bar
        self.status_var = tk.StringVar(value="Έτοιμο.")
        self.lbl_status = ttk.Label(footer_frame, textvariable=self.status_var, style="Status.TLabel", padding=5, anchor="w", relief="sunken")
        self.lbl_status.pack(side="left", fill="x", expand=True, padx=(20, 10))

        # EXIT BUTTON
        btn_exit = ttk.Button(footer_frame, text="✖ Έξοδος", style="Exit.TButton", command=self.on_closing)
        btn_exit.pack(side="right", padx=20)

    # --- ΒΟΗΘΗΤΙΚΕΣ ΣΥΝΑΡΤΗΣΕΙΣ GUI ---
    def show_popup(self, event):
        try:
            self.context_menu.tk_popup(event.x_root, event.y_root)
        finally:
            self.context_menu.grab_release()

    def paste_from_clipboard(self):
        try:
            self.api_key.set(self.root.clipboard_get())
        except tk.TclError:
            pass 

    # --- LOGIC ---
    def load_settings(self):
        if os.path.exists(SETTINGS_FILE):
            try:
                with open(SETTINGS_FILE, "r") as f:
                    data = json.load(f)
                    self.api_key.set(data.get("api_key", ""))
            except: pass

    def save_settings(self):
        with open(SETTINGS_FILE, "w") as f:
            json.dump({"api_key": self.api_key.get()}, f)

    def select_file(self):
        f = filedialog.askopenfilename(filetypes=[("PDF Files", "*.pdf")])
        if f: 
            self.file_path.set(f)
            filename = os.path.basename(f)
            self.lbl_file.config(text=f"📄 {filename}", foreground=COLOR_SUCCESS)

    def log_summary(self, text):
        self.txt_summary.config(state="normal")
        self.txt_summary.delete(1.0, "end")
        self.txt_summary.insert("end", text)
        self.txt_summary.config(state="disabled")

    def append_chat(self, role, text):
        self.chat_history.config(state="normal")
        if role == "User":
            self.chat_history.insert("end", f"{text}\n", "user")
        else:
            self.chat_history.insert("end", f"{text}\n", "bot")
            self.chat_history.insert("end", "────────────────────────────────────────\n", "sep")
        self.chat_history.see("end")
        self.chat_history.config(state="disabled")

    def start_analysis(self):
        if not self.api_key.get() or not self.file_path.get():
            messagebox.showwarning("Προσοχή", "⚠️ Συμπληρώστε API Key και επιλέξτε αρχείο!")
            return

        self.save_settings()
        self.btn_analyze.config(state="disabled")
        self.status_var.set("⏳ Γίνεται upload & processing...")
        self.lbl_status.config(background="#fff3cd", foreground="#856404") 
        
        threading.Thread(target=self.run_analysis, daemon=True).start()

    def run_analysis(self):
        try:
            self.processor = AnalyzerProcessor(self.api_key.get())
            self.processor.upload_and_prep_file(self.file_path.get())
            
            self.root.after(0, lambda: self.status_var.set("📝 Δημιουργία περίληψης..."))
            summary = self.processor.get_summary()
            
            self.root.after(0, lambda: self.log_summary(summary))
            self.root.after(0, lambda: self.status_var.set("✅ Η ανάλυση ολοκληρώθηκε."))
            self.root.after(0, lambda: self.lbl_status.config(background="#d4edda", foreground="#155724")) 
            self.root.after(0, lambda: self.btn_analyze.config(state="normal"))
            self.root.after(0, lambda: self.notebook.select(self.tab_summary)) 
            
        except Exception as e:
            err_msg = str(e)
            print(f"ERROR: {err_msg}") 
            self.root.after(0, lambda: messagebox.showerror("Σφάλμα", f"❌ {err_msg}"))
            self.root.after(0, lambda: self.btn_analyze.config(state="normal"))
            self.root.after(0, lambda: self.status_var.set("❌ Σφάλμα."))
            self.root.after(0, lambda: self.lbl_status.config(background="#f8d7da", foreground="#721c24")) 

    def send_chat_message(self):
        msg = self.entry_chat.get().strip()
        if not msg: return
        if not self.processor: 
            messagebox.showwarning("Info", "Πρώτα κάντε Ανάλυση του αρχείου!")
            return

        self.entry_chat.delete(0, "end")
        self.append_chat("User", msg)
        self.status_var.set("🤔 Το AI σκέφτεται...")

        threading.Thread(target=self.process_chat, args=(msg,), daemon=True).start()

    def process_chat(self, msg):
        try:
            response = self.processor.ask_question(msg)
            self.root.after(0, lambda: self.append_chat("AI", response))
            self.root.after(0, lambda: self.status_var.set("Έτοιμο."))
        except Exception as e:
            self.root.after(0, lambda: self.append_chat("AI", f"Error: {str(e)}"))

    def on_closing(self):
        if messagebox.askokcancel("Έξοδος", "Θέλετε σίγουρα να κλείσετε την εφαρμογή;"):
            self.status_var.set("Καθαρισμός αρχείων...")
            if self.processor:
                threading.Thread(target=self.processor.cleanup).start()
            self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    try:
        from ctypes import windll
        windll.shcore.SetProcessDpiAwareness(1)
    except:
        pass
        
    app = AnalyzerApp(root)
    root.protocol("WM_DELETE_WINDOW", app.on_closing)
    root.mainloop()