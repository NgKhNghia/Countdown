# -*- coding: utf-8 -*-

import customtkinter as ctk
from datetime import datetime
from dateutil.relativedelta import relativedelta
import json
import os
import sys

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


def resource_path(relative_path):
    """
    Hỗ trợ chạy cả file .py và .exe
    """
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.dirname(os.path.abspath(__file__))

    return os.path.join(base_path, relative_path)


APP_DIR = (
    os.path.dirname(sys.executable)
    if getattr(sys, "frozen", False)
    else os.path.dirname(os.path.abspath(__file__))
)

CONFIG_FILE = os.path.join(APP_DIR, "config.json")


class CountdownApp:

    def __init__(self):

        self.root = ctk.CTk()

        self.WIDTH = 420
        self.HEIGHT = 470

        screen_w = self.root.winfo_screenwidth()
        screen_h = self.root.winfo_screenheight()

        x = (screen_w - self.WIDTH) // 2
        y = (screen_h - self.HEIGHT) // 2

        self.root.geometry(
            f"{self.WIDTH}x{self.HEIGHT}+{x}+{y}"
        )

        self.root.title("COUNTDOWN 🏠")
        self.root.resizable(False, False)

        icon_path = resource_path("hourglass.ico")

        if os.path.exists(icon_path):
            try:
                self.root.after(
                    100,
                    lambda: self.root.iconbitmap(icon_path)
                )
            except Exception:
                pass

        self.config = self.load_config()

        self.card = ctk.CTkFrame(
            self.root,
            corner_radius=20,
            fg_color="#2B2B2B"
        )

        self.card.pack(
            fill="both",
            expand=True,
            padx=12,
            pady=12
        )

        self.build_ui()

        self.root.protocol(
            "WM_DELETE_WINDOW",
            self.on_close
        )

        self.update_countdown()

    # ==================================================
    # CONFIG
    # ==================================================

    def load_config(self):

        default = {
            "start_date": "2026-10-04",
            "end_date": "2028-10-31"
        }

        try:
            if os.path.exists(CONFIG_FILE):

                with open(
                    CONFIG_FILE,
                    "r",
                    encoding="utf-8"
                ) as f:

                    return json.load(f)

        except Exception:
            pass

        try:
            with open(
                CONFIG_FILE,
                "w",
                encoding="utf-8"
            ) as f:

                json.dump(
                    default,
                    f,
                    ensure_ascii=False,
                    indent=4
                )

        except Exception:
            pass

        return default

    def save_config(self):

        try:

            datetime.strptime(
                self.start_entry.get(),
                "%Y-%m-%d"
            )

            datetime.strptime(
                self.end_entry.get(),
                "%Y-%m-%d"
            )

            data = {
                "start_date": self.start_entry.get(),
                "end_date": self.end_entry.get()
            }

            with open(
                CONFIG_FILE,
                "w",
                encoding="utf-8"
            ) as f:

                json.dump(
                    data,
                    f,
                    ensure_ascii=False,
                    indent=4
                )

        except Exception:
            pass

    def on_close(self):

        self.save_config()
        self.root.destroy()

    # ==================================================
    # UI
    # ==================================================

    def build_ui(self):

        title = ctk.CTkLabel(
            self.card,
            text="ĐI THẬT XA\nĐỂ TRỞ VỀ",
            font=("Segoe UI", 24, "bold")
        )

        title.pack(
            pady=(15, 8)
        )

        date_frame = ctk.CTkFrame(
            self.card,
            fg_color="transparent"
        )

        date_frame.pack(
            pady=(5, 10)
        )

        self.start_entry = ctk.CTkEntry(
            date_frame,
            width=140
        )

        self.start_entry.insert(
            0,
            self.config.get(
                "start_date",
                "2026-10-04"
            )
        )

        self.start_entry.grid(
            row=0,
            column=0,
            padx=8
        )

        self.end_entry = ctk.CTkEntry(
            date_frame,
            width=140
        )

        self.end_entry.insert(
            0,
            self.config.get(
                "end_date",
                "2028-10-31"
            )
        )

        self.end_entry.grid(
            row=0,
            column=1,
            padx=8
        )

        self.start_entry.bind(
            "<FocusOut>",
            lambda event: self.save_config()
        )

        self.end_entry.bind(
            "<FocusOut>",
            lambda event: self.save_config()
        )

        self.day_label = ctk.CTkLabel(
            self.card,
            text="",
            font=("Segoe UI", 38, "bold"),
            anchor="center",
            justify="center"
        )

        self.day_label.pack(
            pady=(10, 0)
        )

        self.time_label = ctk.CTkLabel(
            self.card,
            text="",
            font=("Consolas", 24, "bold")
        )

        self.time_label.pack()

        self.month_label = ctk.CTkLabel(
            self.card,
            text="",
            font=("Segoe UI", 14)
        )

        self.month_label.pack(
            pady=(5, 12)
        )

        ctk.CTkLabel(
            self.card,
            text="Tiến độ hành trình",
            font=("Segoe UI", 15, "bold")
        ).pack(
            pady=(5, 5)
        )

        self.progress = ctk.CTkProgressBar(
            self.card,
            width=300
        )

        self.progress.pack(
            pady=(8, 8)
        )

        self.progress.set(0)

        self.progress_label = ctk.CTkLabel(
            self.card,
            text="0%"
        )

        self.progress_label.pack()

        ctk.CTkLabel(
            self.card,
            text="Cứ đi rồi sẽ về 🏠",
            font=("Segoe UI", 14, "italic"),
            text_color="#66AAFF"
        ).pack(
            pady=(12, 5)
        )

    # ==================================================
    # COUNTDOWN
    # ==================================================

    def update_countdown(self):

        try:

            start = datetime.strptime(
                self.start_entry.get(),
                "%Y-%m-%d"
            )

            end = datetime.strptime(
                self.end_entry.get(),
                "%Y-%m-%d"
            )

            now = datetime.now()

            remain = end - now

            sec = int(
                remain.total_seconds()
            )

            if sec <= 0:

                self.day_label.configure(
                    text="ĐÃ VỀ NHÀ 🏠",
                    text_color="gold"
                )

                self.time_label.configure(
                    text="00:00:00",
                    text_color="#00DD88"
                )

            else:

                days = remain.days

                h = (sec % 86400) // 3600
                m = (sec % 3600) // 60
                s = sec % 60

                if days < 30:
                    color = "#FF6666"
                elif days < 100:
                    color = "#FFB347"
                else:
                    color = "#00CC66"

                self.day_label.configure(
                    text=f"{days} ngày",
                    text_color=color
                )

                self.time_label.configure(
                    text=f"{h:02}:{m:02}:{s:02}",
                    text_color=color
                )

            rd = relativedelta(
                end,
                now
            )

            months = (
                rd.years * 12 +
                rd.months
            )

            self.month_label.configure(
                text=f"({months} tháng {rd.days} ngày)"
            )

            total = (
                end - start
            ).total_seconds()

            if total > 0:

                passed = (
                    now - start
                ).total_seconds()

                percent = max(
                    0,
                    min(
                        100,
                        passed / total * 100
                    )
                )

            else:
                percent = 0

            self.progress.set(
                percent / 100
            )

            self.progress_label.configure(
                text=f"{percent:.1f}%"
            )

        except Exception:

            self.day_label.configure(
                text="Sai định dạng ngày",
                text_color="#FF6666"
            )

        self.root.after(
            1000,
            self.update_countdown
        )

    # ==================================================

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":

    app = CountdownApp()
    app.run()
