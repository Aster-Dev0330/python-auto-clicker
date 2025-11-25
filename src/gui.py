# gui.py

import tkinter as tk
from tkinter import messagebox
from clicker_logic import find_and_click
from config import TARGET_IMAGE_FILENAME

class AutoClickerApp:
    def __init__(self, master):
        self.master = master
        master.title("アズレン自動周回ツール")
        master.geometry("300x100")
        
        self.create_widgets()

    def create_widgets(self):
        # 「開始」ボタンの作成
        self.start_button = tk.Button(
            self.master, 
            text="▶️ 開始", 
            command=self.handle_start_click,  # 呼び出すメソッド
            font=("Helvetica", 16),
            width=15,
            height=2
        )
        self.start_button.pack(pady=20)

    def handle_start_click(self):
        """
        「開始」ボタンが押されたときに実行されるハンドラー
        """
        # ロジックファイルから find_and_click 関数を呼び出す
        success, message = find_and_click(TARGET_IMAGE_FILENAME)

        if success:
            messagebox.showinfo("成功", message)
        else:
            messagebox.showerror("エラー", message)