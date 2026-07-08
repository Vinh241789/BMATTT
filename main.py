# main.py
import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import hashlib

# Import logic từ 2 file vệ tinh bên cạnh
import crypto_modules as crypto
import game_logic as logic

class CryptoQuestGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Crypto Quest V2 - Secure System Challenge")
        self.root.geometry("700x500")
        self.root.configure(bg="#1a1a24")
        
        self.username = ""
        self.level = 1
        self.score = 1000
        
        self.create_login_screen()

    def clear_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    # =========================================================================
    # ĐANG NHẬP / TIẾP TỤC
    # =========================================================================
    def create_login_screen(self):
        self.clear_screen()
        title = tk.Label(self.root, text="🔑 CRYPTO QUEST V2 🔑", font=("Consolas", 24, "bold"), fg="#2ecc71", bg="#1a1a24")
        title.pack(pady=50)
        
        lbl_user = tk.Label(self.root, text="Nhập tên người chơi / Mã SV:", font=("Arial", 12), fg="#cfd8dc", bg="#1a1a24")
        lbl_user.pack(pady=5)
        
        self.entry_user = tk.Entry(self.root, font=("Arial", 14), width=22, justify="center", bg="#2c3e50", fg="white", insertbackground="white")
        self.entry_user.pack(pady=10)
        
        btn_new = tk.Button(self.root, text="Chơi Mới (Bắt Đầu)", font=("Arial", 11, "bold"), bg="#27ae60", fg="white", width=18, command=self.start_new_game)
        btn_new.pack(pady=10)
        
        btn_cont = tk.Button(self.root, text="Tiếp Tục (Tải Tiến Độ)", font=("Arial", 11, "bold"), bg="#2980b9", fg="white", width=18, command=self.load_game_progress)
        btn_cont.pack(pady=5)

    def start_new_game(self):
        self.username = self.entry_user.get().strip()
        if not self.username:
            messagebox.showwarning("Thông báo", "Vui lòng nhập tên người chơi!")
            return
        self.level = 1
        self.score = 1000
        self.load_level()

    def load_game_progress(self):
        self.username = self.entry_user.get().strip()
        if not self.username:
            messagebox.showwarning("Thông báo", "Vui lòng nhập tên để tìm dữ liệu cũ!")
            return
        
        self.level, self.score = logic.load_game(self.username)
        if self.level > 1 or self.score != 1000:
            messagebox.showinfo("Thành công", f"Chào mừng trở lại! Khôi phục đến Màn {self.level}")
        self.load_level()

    # =========================================================================
    # ĐIỀU HƯỚNG & TIÊU ĐỀ
    # =========================================================================
    def load_level(self):
        if self.level == 1: self.screen_level_1()
        elif self.level == 2: self.screen_level_2()
        elif self.level == 3: self.screen_level_3()
        elif self.level == 4: self.screen_level_4()
        elif self.level == 5: self.screen_level_5()
        elif self.level == 6: self.screen_end_game()

    def create_header(self, title_text):
        self.clear_screen()
        header_frame = tk.Frame(self.root, bg="#2c3e50", height=40)
        header_frame.pack(fill="x", side="top")
        
        lbl_info = tk.Label(header_frame, text=f"👤: {self.username}  |  🏆 Điểm: {self.score}  |  🎮 Màn: {self.level}/5", font=("Consolas", 11, "bold"), fg="#f1c40f", bg="#2c3e50")
        lbl_info.pack(side="left", padx=15, pady=8)
        
        lbl_title = tk.Label(self.root, text=title_text, font=("Arial", 16, "bold"), fg="#e74c3c", bg="#1a1a24")
        lbl_title.pack(pady=20)

    # =========================================================================
    # MÀN 1 ĐẾN MÀN 5
    # =========================================================================
    def screen_level_1(self):
        self.create_header("MÀN 1: MẬT THƯ CỔ ĐẠI")
        content = "Nhiệm vụ: Giải mã mật thư dịch vòng (shift = 3) để tìm mảnh bản đồ.\n\nBản mã nhận được: 'wkh ohvw txlgh'"
        lbl_content = tk.Label(self.root, text=content, font=("Arial", 12), fg="white", bg="#1a1a24", justify="center")
        lbl_content.pack(pady=15)
        
        self.ans_entry = tk.Entry(self.root, font=("Arial", 13), width=30, justify="center")
        self.ans_entry.pack(pady=10)
        
        btn_submit = tk.Button(self.root, text="Nộp Đáp Án", font=("Arial", 11, "bold"), bg="#27ae60", fg="white", width=12, command=self.check_level_1)
        btn_submit.pack(pady=5)
        
        btn_hint = tk.Button(self.root, text="💡 Gợi Ý (-50đ)", font=("Arial", 10, "italic"), bg="#f39c12", fg="white", command=lambda: self.get_hint(
            "Mật mã Caesar dịch lùi 3 bước trong bảng chữ cái (w -> t, k -> h...).\nĐáp án mang ý nghĩa: 'Người dẫn đường tốt nhất'."
        ))
        btn_hint.pack(pady=5)

    def check_level_1(self):
        if self.ans_entry.get().strip().lower() == "the best guide":
            self.pass_level(200, "Chính xác! Mã Caesar rất yếu vì không gian khóa nhỏ (25 khóa), dễ bị bẻ gãy bằng Brute-force.")
        else: self.fail_action(50)

    def screen_level_2(self):
        self.create_header("MÀN 2: HÒM TIẾP TẾ TOÀN VẸN")
        original_hash = hashlib.sha256(b"NhuYeuPhamGoc").hexdigest()
        content = f"Nhiệm vụ: Chọn đúng hòm tiếp tế nguyên vẹn dựa vào mã hash gốc.\n\nMã SHA-256 gốc: {original_hash}\n"
        lbl_content = tk.Label(self.root, text=content, font=("Arial", 11), fg="white", bg="#1a1a24")
        lbl_content.pack(pady=5)
        
        hash_a = hashlib.sha256(b"NhuYeuPhamGia").hexdigest()
        btn_a = tk.Button(self.root, text=f"📦 HÒM A (Mã hash: {hash_a})", font=("Consolas", 10), bg="#c0392b", fg="white", anchor="w", padx=10, command=lambda: self.fail_action(50))
        btn_a.pack(pady=10, fill="x", padx=40)
        
        btn_b = tk.Button(self.root, text=f"📦 HÒM B (Mã hash: {original_hash})", font=("Consolas", 10), bg="#27ae60", fg="white", anchor="w", padx=10, command=lambda: self.pass_level(200, "Xuất sắc! Hàm băm giúp đảm bảo tính toàn vẹn (Integrity)."))
        btn_b.pack(pady=5, fill="x", padx=40)
        
        btn_hint = tk.Button(self.root, text="💡 Gợi Ý (-50đ)", font=("Arial", 10, "italic"), bg="#f39c12", fg="white", command=lambda: self.get_hint(
            "Hàm băm là duy nhất. Bạn chỉ cần tìm xem mã Hash của hòm nào trùng khớp hoàn toàn từng ký tự với mã gốc."
        ))
        btn_hint.pack(pady=15)

    def screen_level_3(self):
        self.create_header("MÀN 3: CHÌA KHÓA ĐỐI XỨNG")
        secret_msg = "OPENDOOR"
        cipher_bytes = [ord(secret_msg[i]) ^ ord("ABC"[i % 3]) for i in range(len(secret_msg))]
        
        content = f"Nhiệm vụ: Sử dụng khóa đối xứng 'ABC' để giải mã chuỗi ASCII tìm mật khẩu mở cửa.\n\nBản mã nhận được (dạng số ASCII): {cipher_bytes}"
        lbl_content = tk.Label(self.root, text=content, font=("Arial", 11), fg="white", bg="#1a1a24")
        lbl_content.pack(pady=15)
        
        self.ans_entry = tk.Entry(self.root, font=("Arial", 13), width=30, justify="center")
        self.ans_entry.pack(pady=5)
        
        btn_submit = tk.Button(self.root, text="Nộp Đáp Án", font=("Arial", 11, "bold"), bg="#27ae60", fg="white", width=12, command=self.check_level_3)
        btn_submit.pack(pady=5)
        
        btn_hint = tk.Button(self.root, text="💡 Gợi Ý (-50đ)", font=("Arial", 10, "italic"), bg="#f39c12", fg="white", command=lambda: self.get_hint(
            "Phép toán XOR có tính đảo ngược. Hãy lấy từng số đem XOR tuần hoàn lần lượt với mã ASCII của chữ 'A', 'B', 'C'. Đáp án mang nghĩa 'MỞ CỬA'."
        ))
        btn_hint.pack(pady=5)

    def check_level_3(self):
        if self.ans_entry.get().strip().upper() == "OPENDOOR":
            self.pass_level(200, "Chính xác! Mã đối xứng (AES, DES) dùng chung 1 khóa cho cả hai quá trình.")
        else: self.fail_action(50)

    def screen_level_4(self):
        self.create_header("MÀN 4: BẪY DÙNG LẠI NONCE")
        content = "[Nhiệm vụ PHÁT HIỆN LỖI BẢO MẬT]\nTình huống: Lính canh sử dụng lại cùng một cặp (Key, Nonce) cho 2 tin nhắn liên tiếp.\nHệ thống này đang gặp nguy cơ gì?"
        lbl_content = tk.Label(self.root, text=content, font=("Arial", 11), fg="white", bg="#1a1a24", justify="center")
        lbl_content.pack(pady=15)
        
        btn_1 = tk.Button(self.root, text="1. Hệ thống an toàn vì khóa mật K vẫn được lính canh giữ kín.", font=("Arial", 11), bg="#34495e", fg="white", anchor="w", padx=10, command=lambda: self.fail_action(100))
        btn_1.pack(pady=5, fill="x", padx=30)
        
        btn_2 = tk.Button(self.root, text="2. Lỗi 'Nonce Reuse'! Kẻ tấn công XOR 2 bản mã để triệt tiêu hoàn toàn Keystream.", font=("Arial", 11), bg="#34495e", fg="white", anchor="w", padx=10, command=lambda: self.pass_level(200, "Chuẩn xác! Nonce chỉ được dùng MỘT LẦN. Dùng lại Nonce khiến chuỗi Keystream trùng lặp."))
        btn_2.pack(pady=5, fill="x", padx=30)
        
        btn_hint = tk.Button(self.root, text="💡 Gợi Ý (-50đ)", font=("Arial", 10, "italic"), bg="#f39c12", fg="white", command=lambda: self.get_hint(
            "Từ 'Nonce' nghĩa là 'Number used once' (Số dùng một lần). Việc dùng lại nó trong mã dòng là lỗ hổng chí mạng."
        ))
        btn_hint.pack(pady=15)

    def screen_level_5(self):
        self.create_header("MÀN 5: CĂN HẦM KHÔNG SALT")
        target_hash = hashlib.sha256(b"password").hexdigest()
        content = f"[Nhiệm vụ PHÁT HIỆN LỖI BẢO MẬT]\nTình huống: DB rò rỉ mã hash mật khẩu của thủ lĩnh: {target_hash}\nHệ thống đã phạm phải sai lầm bảo mật nào?"
        lbl_content = tk.Label(self.root, text=content, font=("Arial", 11), fg="white", bg="#1a1a24", justify="center")
        lbl_content.pack(pady=15)
        
        btn_1 = tk.Button(self.root, text="1. Lỗi 'No Salt'! Kẻ tấn công có thể dùng Rainbow Table tra cứu ngược mật khẩu.", font=("Arial", 11), bg="#34495e", fg="white", anchor="w", padx=10, command=self.trigger_rainbow_table)
        btn_1.pack(pady=5, fill="x", padx=30)
        
        btn_2 = tk.Button(self.root, text="2. Không có lỗi. Mã băm SHA-256 là một chiều nên không thể giải mã ngược.", font=("Arial", 11), bg="#34495e", fg="white", anchor="w", padx=10, command=lambda: self.fail_action(100))
        btn_2.pack(pady=5, fill="x", padx=30)
        
        btn_hint = tk.Button(self.root, text="💡 Gợi Ý (-50đ)", font=("Arial", 10, "italic"), bg="#f39c12", fg="white", command=lambda: self.get_hint(
            "Băm mật khẩu thông thường không có muối (Salt) sẽ khiến mật khẩu giống nhau sinh ra hash giống nhau, dễ bị dò bằng bảng tính sẵn."
        ))
        btn_hint.pack(pady=15)

    def trigger_rainbow_table(self):
        self.clear_screen()
        lbl_load = tk.Label(self.root, text="🔍 Đang tiến hành quét cơ sở dữ liệu Rainbow Table...", font=("Arial", 12), fg="#f1c40f", bg="#1a1a24")
        lbl_load.pack(pady=40)
        
        progress = ttk.Progressbar(self.root, orient="horizontal", length=400, mode="determinate")
        progress.pack(pady=10)
        
        def run_progressbar(value=0):
            if value <= 100:
                progress['value'] = value
                lbl_load.config(text=f"🔍 Đang dò quét mã băm từ crypto_modules... {value}%")
                self.root.after(20, lambda: run_progressbar(value + 4))
            else:
                progress.destroy()
                # Gọi bảng Rainbow Table từ file crypto_modules ra sử dụng
                target_hash = hashlib.sha256(b"password").hexdigest()
                pwd_goc = crypto.RAINBOW_TABLE.get(target_hash)
                self.pass_level(200, f"Thành công! Rainbow Table đã tìm ra mật khẩu gốc là: '{pwd_goc}'.\n\n[Lý thuyết]: Hãy nâng cấp hệ thống bằng cơ chế Salt để bảo vệ dữ liệu.")
                
        run_progressbar()

    # =========================================================================
    # LOGIC PHỤ: ĐÚNG / SAI / GỢI Ý / KẾT THÚC
    # =========================================================================
    def get_hint(self, hint_text):
        self.score -= 50
        messagebox.showinfo("💡 GỢI Ý DÀNH CHO BẠN", hint_text)
        self.load_level()

    def pass_level(self, bonus_score, crypto_knowledge):
        self.score += bonus_score
        messagebox.showinfo("🎉 CHÍNH XÁC!", f"+{bonus_score} Điểm!\n\n📖 KIẾN THỨC BẢO MẬT:\n{crypto_knowledge}")
        self.level += 1
        logic.save_game(self.username, self.level, self.score) # Gọi hàm lưu từ game_logic
        self.load_level()

    def fail_action(self, penalty):
        self.score -= penalty
        def flash(count=0):
            if count < 4:
                current_bg = self.root.cget("bg")
                next_bg = "#c0392b" if current_bg != "#c0392b" else "#1a1a24"
                self.root.configure(bg=next_bg)
                self.root.after(100, lambda: flash(count + 1))
            else:
                self.root.configure(bg="#1a1a24")
                messagebox.showerror("❌ SAI RỒI!", f"Đáp án không chính xác. Bạn bị trừ {penalty} điểm!")
                if self.score <= 0:
                    messagebox.showerror("💀 GAME OVER", "Bạn đã hết sạch điểm số tích lũy!")
                    self.create_login_screen()
                else: self.load_level()
        flash()

    def screen_end_game(self):
        self.clear_screen()
        title = tk.Label(self.root, text="🏆 VIỄN CHINH THÀNH CÔNG 🏆", font=("Arial", 22, "bold"), fg="#f1c40f", bg="#1a1a24")
        title.pack(pady=60)
        
        end_text = f"Chúc mừng hiệp sĩ {self.username}!\nBạn đã hoàn thành xuất sắc khóa huấn luyện FIT4012.\n\nTổng điểm danh dự đạt được: {self.score} điểm."
        lbl_end = tk.Label(self.root, text=end_text, font=("Arial", 13), fg="white", bg="#1a1a24", justify="center")
        lbl_end.pack(pady=10)
        
        btn_exit = tk.Button(self.root, text="Thoát Trò Chơi", font=("Arial", 11, "bold"), bg="#e74c3c", fg="white", width=15, command=self.root.quit)
        btn_exit.pack(pady=40)

if __name__ == "__main__":
    root = tk.Tk()
    app = CryptoQuestGUI(root)
    root.mainloop()