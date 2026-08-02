import os
import threading
import requests
import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
from PIL import Image, ImageTk  # - coded by Mr.Rm19 - ramdan19id[at]gmail.com - github.com/Rm19x - 

class MrRm19CheckerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Mr.Rm19 Checker Content - DEVELOPER REQ")
        self.root.geometry("720x700")
        self.root.resizable(True, True)
        self.root.configure(bg="#120303")  # - coded by Mr.Rm19 - ramdan19id[at]gmail.com - github.com/Rm19x - 

        # - coded by Mr.Rm19 - ramdan19id[at]gmail.com - github.com/Rm19x - 
        self.file_path = tk.StringVar()
        self.path_target = tk.StringVar(value="masukan nama file ")
        self.target_content = tk.StringVar(value="masukan isi konten")
        self.threads_count = tk.IntVar(value=10)

        # - coded by Mr.Rm19 - ramdan19id[at]gmail.com - github.com/Rm19x - 
        self.count_total = 0
        self.count_valid = 0
        self.count_not_match = 0
        self.count_error = 0
        self.is_running = False

        # - coded by Mr.Rm19 - ramdan19id[at]gmail.com - github.com/Rm19x - 
        self.COLOR_BG = "#120303"
        self.COLOR_PANEL = "#1c0808"
        self.COLOR_HEADER = "#2b0a0a"
        self.COLOR_GOLD = "#d4af37"      
        self.COLOR_GOLD_LIGHT = "#f3e5ab" 
        self.COLOR_RED_ACCENT = "#8b0000" 
        self.COLOR_RED_BRIGHT = "#ff4d4d" 
        self.COLOR_TEXT = "#f0e6d2"      

        # - coded by Mr.Rm19 - ramdan19id[at]gmail.com - github.com/Rm19x - 
        requests.packages.urllib3.disable_warnings()

        self._build_ui()

    def _build_ui(self):
        # - coded by Mr.Rm19 - ramdan19id[at]gmail.com - github.com/Rm19x - 
        header_frame = tk.Frame(self.root, bg=self.COLOR_HEADER, padx=10, pady=10)
        header_frame.pack(fill="x")

        # - coded by Mr.Rm19 - ramdan19id[at]gmail.com - github.com/Rm19x - 
        title_container = tk.Frame(header_frame, bg=self.COLOR_HEADER)
        title_container.pack()

        #- coded by Mr.Rm19 - ramdan19id[at]gmail.com - github.com/Rm19x - 
        logo_path = "logo.png"
        if os.path.exists(logo_path):
            try:
                img = Image.open(logo_path)
                img = img.resize((45, 45), Image.Resampling.LANCZOS)
                self.logo_img = ImageTk.PhotoImage(img)
                logo_label = tk.Label(title_container, image=self.logo_img, bg=self.COLOR_HEADER)
                logo_label.pack(side="left", padx=10)
            except Exception as e:
                print(f"Gagal memuat logo: {e}")

        # - coded by Mr.Rm19 - ramdan19id[at]gmail.com - github.com/Rm19x - 
        text_frame = tk.Frame(title_container, bg=self.COLOR_HEADER)
        text_frame.pack(side="left")

        title_label = tk.Label(
            text_frame, 
            text="Mr.Rm19 Checker Content", 
            font=("Helvetica", 16, "bold"), 
            fg=self.COLOR_GOLD, 
            bg=self.COLOR_HEADER
        )
        title_label.pack(anchor="w")

        subtitle_label = tk.Label(
            text_frame, 
            text="Multi-Threaded Web Sitemap & Content Verifier", 
            font=("Helvetica", 9, "italic"), 
            fg=self.COLOR_GOLD_LIGHT, 
            bg=self.COLOR_HEADER
        )
        subtitle_label.pack(anchor="w")

        #- coded by Mr.Rm19 - ramdan19id[at]gmail.com - github.com/Rm19x - 
        input_frame = tk.LabelFrame(
            self.root, text=" Input Parameter ", font=("Helvetica", 10, "bold"),
            fg=self.COLOR_GOLD, bg=self.COLOR_PANEL, padx=10, pady=10, bd=1, relief="solid"
        )
        input_frame.pack(fill="x", padx=15, pady=10)

        # - coded by Mr.Rm19 - ramdan19id[at]gmail.com - github.com/Rm19x - 
        tk.Label(input_frame, text="File List Domain:", fg=self.COLOR_TEXT, bg=self.COLOR_PANEL).grid(row=0, column=0, sticky="w", pady=5)
        tk.Entry(input_frame, textvariable=self.file_path, width=42, bg="#2d1212", fg=self.COLOR_GOLD_LIGHT, insertbackground="white").grid(row=0, column=1, padx=5, pady=5)
        tk.Button(input_frame, text="Browse...", command=self.browse_file, bg=self.COLOR_GOLD, fg="#120303", font=("Helvetica", 9, "bold"), activebackground=self.COLOR_GOLD_LIGHT).grid(row=0, column=2, padx=5, pady=5)

        # - coded by Mr.Rm19 - ramdan19id[at]gmail.com - github.com/Rm19x - 
        tk.Label(input_frame, text="Path / Sitemap:", fg=self.COLOR_TEXT, bg=self.COLOR_PANEL).grid(row=1, column=0, sticky="w", pady=5)
        tk.Entry(input_frame, textvariable=self.path_target, width=42, bg="#2d1212", fg=self.COLOR_GOLD_LIGHT, insertbackground="white").grid(row=1, column=1, padx=5, pady=5, columnspan=2, sticky="w")

        # - coded by Mr.Rm19 - ramdan19id[at]gmail.com - github.com/Rm19x - 
        tk.Label(input_frame, text="Konten yang Dicari:", fg=self.COLOR_TEXT, bg=self.COLOR_PANEL).grid(row=2, column=0, sticky="w", pady=5)
        tk.Entry(input_frame, textvariable=self.target_content, width=42, bg="#2d1212", fg=self.COLOR_GOLD_LIGHT, insertbackground="white").grid(row=2, column=1, padx=5, pady=5, columnspan=2, sticky="w")

        # - coded by Mr.Rm19 - ramdan19id[at]gmail.com - github.com/Rm19x - 
        tk.Label(input_frame, text="Max Threads (Kecepatan):", fg=self.COLOR_TEXT, bg=self.COLOR_PANEL).grid(row=3, column=0, sticky="w", pady=5)
        tk.Spinbox(input_frame, from_=1, to=100, textvariable=self.threads_count, width=10, bg="#2d1212", fg=self.COLOR_GOLD_LIGHT, buttonbackground=self.COLOR_GOLD).grid(row=3, column=1, padx=5, pady=5, sticky="w")

        # - coded by Mr.Rm19 - ramdan19id[at]gmail.com - github.com/Rm19x - 
        btn_frame = tk.Frame(self.root, bg=self.COLOR_BG)
        btn_frame.pack(fill="x", padx=15, pady=5)

        self.btn_start = tk.Button(
            btn_frame, text="▶ START CHECKING", font=("Helvetica", 11, "bold"), 
            bg=self.COLOR_GOLD, fg="#120303", activebackground=self.COLOR_GOLD_LIGHT,
            command=self.start_checking, pady=6, cursor="hand2"
        )
        self.btn_start.pack(fill="x", expand=True)

        # - coded by Mr.Rm19 - ramdan19id[at]gmail.com - github.com/Rm19x - 
        stats_frame = tk.LabelFrame(
            self.root, text=" Live Statistics ", font=("Helvetica", 10, "bold"),
            fg=self.COLOR_GOLD, bg=self.COLOR_PANEL, padx=10, pady=5, bd=1, relief="solid"
        )
        stats_frame.pack(fill="x", padx=15, pady=5)

        self.lbl_total = tk.Label(stats_frame, text="Total: 0", font=("Helvetica", 10, "bold"), fg=self.COLOR_TEXT, bg=self.COLOR_PANEL)
        self.lbl_total.grid(row=0, column=0, padx=15)

        self.lbl_valid = tk.Label(stats_frame, text="Valid (Match): 0", font=("Helvetica", 10, "bold"), fg=self.COLOR_GOLD, bg=self.COLOR_PANEL)
        self.lbl_valid.grid(row=0, column=1, padx=15)

        self.lbl_not_match = tk.Label(stats_frame, text="Tidak Match: 0", font=("Helvetica", 10, "bold"), fg="#e67e22", bg=self.COLOR_PANEL)
        self.lbl_not_match.grid(row=0, column=2, padx=15)

        self.lbl_error = tk.Label(stats_frame, text="Gagal/Error: 0", font=("Helvetica", 10, "bold"), fg=self.COLOR_RED_BRIGHT, bg=self.COLOR_PANEL)
        self.lbl_error.grid(row=0, column=3, padx=15)

        # - coded by Mr.Rm19 - ramdan19id[at]gmail.com - github.com/Rm19x - 
        log_frame = tk.LabelFrame(
            self.root, text=" Output Log ", font=("Helvetica", 10, "bold"),
            fg=self.COLOR_GOLD, bg=self.COLOR_PANEL, bd=1, relief="solid"
        )
        log_frame.pack(fill="both", expand=True, padx=15, pady=10)

        self.log_box = scrolledtext.ScrolledText(log_frame, state='disabled', font=("Consolas", 9), bg="#0a0202", fg=self.COLOR_TEXT)
        self.log_box.pack(fill="both", expand=True, padx=5, pady=5)

        # - coded by Mr.Rm19 - ramdan19id[at]gmail.com - github.com/Rm19x - 
        self.log_box.tag_config('VALID', foreground=self.COLOR_GOLD)
        self.log_box.tag_config('NOT_MATCH', foreground='#e67e22')
        self.log_box.tag_config('ERROR', foreground=self.COLOR_RED_BRIGHT)
        self.log_box.tag_config('INFO', foreground='#64b5f6')

    def browse_file(self):
        filename = filedialog.askopenfilename(title="Pilih File List Domain", filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")])
        if filename:
            self.file_path.set(filename)

    def log(self, message, tag="INFO"):
        self.log_box.config(state='normal')
        self.log_box.insert(tk.END, message + "\n", tag)
        self.log_box.see(tk.END)
        self.log_box.config(state='disabled')

    def reset_counters(self):
        self.count_total = 0
        self.count_valid = 0
        self.count_not_match = 0
        self.count_error = 0
        self.update_stats_ui()

    def update_stats_ui(self):
        self.lbl_total.config(text=f"Total: {self.count_total}")
        self.lbl_valid.config(text=f"Valid (Match): {self.count_valid}")
        self.lbl_not_match.config(text=f"Tidak Match: {self.count_not_match}")
        self.lbl_error.config(text=f"Gagal/Error: {self.count_error}")

    def start_checking(self):
        if self.is_running:
            messagebox.showwarning("Peringatan", "Proses pengecekan sedang berjalan!")
            return

        file_list = self.file_path.get().strip()
        if not file_list or not os.path.exists(file_list):
            messagebox.showerror("Error", "File list domain tidak valid atau belum dipilih!")
            return

        self.is_running = True
        self.btn_start.config(state='disabled', text="PROCESSING... by Mr.Rm19", bg=self.COLOR_RED_ACCENT, fg="white")
        self.reset_counters()

        # - coded by Mr.Rm19 - ramdan19id[at]gmail.com - github.com/Rm19x - 
        threading.Thread(target=self.process_checker, args=(file_list,), daemon=True).start()

    def process_checker(self, file_list):
        path = self.path_target.get().strip().lstrip('/')
        target_content = self.target_content.get().strip()
        max_threads = self.threads_count.get()

        with open(file_list, 'r', encoding='utf-8') as f:
            domains = [line.strip() for line in f if line.strip()]

        self.count_total = len(domains)
        self.root.after(0, self.update_stats_ui)
        self.root.after(0, lambda: self.log(f"[*] Memulai pengecekan {self.count_total} domain...", "INFO"))

        semaphore = threading.Semaphore(max_threads)
        threads = []

        for domain in domains:
            if not domain.startswith(('http://', 'https://')):
                url = f"http://{domain}/{path}"
            else:
                url = f"{domain.rstrip('/')}/{path}"

            t = threading.Thread(target=self.check_single_url, args=(url, target_content, semaphore))
            threads.append(t)
            t.start()

        for t in threads:
            t.join()

        self.is_running = False
        self.root.after(0, lambda: self.btn_start.config(state='normal', text=" START CHECKING", bg=self.COLOR_GOLD, fg="#120303"))
        self.root.after(0, lambda: self.log("\n Pengecekan Selesai! Hasil cocok tersimpan di 'found.txt'", "INFO"))
        self.root.after(0, lambda: messagebox.showinfo("Selesai", f"Pengecekan Selesai!\nValid: {self.count_valid}\nTidak Match: {self.count_not_match}\nGagal: {self.count_error}"))

    def check_single_url(self, url, target_content, semaphore):
        semaphore.acquire()
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        }
        try:
            response = requests.get(url, headers=headers, timeout=10, verify=False)
            if response.status_code == 200 and target_content in response.text:
                self.count_valid += 1
                self.root.after(0, lambda: self.log(f"[ MATCH ] {url}", "VALID"))
                with open("found.txt", "a", encoding="utf-8") as f:
                    f.write(f"{url}\n")
            else:
                self.count_not_match += 1
                self.root.after(0, lambda: self.log(f"[ NOT MATCH / {response.status_code} ] {url}", "NOT_MATCH"))
        except Exception:
            self.count_error += 1
            self.root.after(0, lambda: self.log(f"[ ERROR / TIMEOUT ] {url}", "ERROR"))
        finally:
            self.root.after(0, self.update_stats_ui)
            semaphore.release()

if __name__ == "__main__":
    root = tk.Tk()
    app = MrRm19CheckerGUI(root)
    root.mainloop()