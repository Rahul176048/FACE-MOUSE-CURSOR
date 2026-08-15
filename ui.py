import os
import customtkinter as ctk
from PIL import Image, ImageTk

from config import *
from tracker import FaceTracker


class FaceMouseUI(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.tracking = False
        self.tracker = FaceTracker()

        self.setup_window()
        self.create_layout()

        self.update_preview()

    def setup_window(self):

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.title("FaceMouse AI")

        self.geometry("1600x940")
        self.minsize(1500, 860)

        self.configure(fg_color="#090d16")

        icon_path = "assets/app.ico"

        if os.path.exists(icon_path):
            try:
                self.iconbitmap(icon_path)
            except Exception:
                pass

    def create_layout(self):

        self.sidebar = ctk.CTkFrame(
            self,
            width=340,
            fg_color="#0d1320",
            corner_radius=0
        )

        self.sidebar.pack(side="left", fill="y")

        self.logo = ctk.CTkLabel(
            self.sidebar,
            text="FaceMouse AI",
            font=("Segoe UI", 40, "bold"),
            text_color="#ffffff"
        )

        self.logo.pack(pady=(38, 0))

        self.subtitle = ctk.CTkLabel(
            self.sidebar,
            text="By collabration of Nikhil,Rahul & Rohit",
            font=("Segoe UI", 15),
            text_color="#7dd3fc"
        )

        self.subtitle.pack(pady=(6, 30))

        self.line = ctk.CTkFrame(
            self.sidebar,
            height=2,
            fg_color="#132033"
        )

        self.line.pack(fill="x", padx=28, pady=(0, 28))

        self.status_card = ctk.CTkFrame(
            self.sidebar,
            fg_color="#111827",
            corner_radius=24,
            border_width=1,
            border_color="#16345f"
        )

        self.status_card.pack(fill="x", padx=24)

        self.status_title = ctk.CTkLabel(
            self.status_card,
            text="SYSTEM STATUS",
            font=("Segoe UI", 14, "bold"),
            text_color="#38bdf8"
        )

        self.status_title.pack(pady=(22, 12))

        self.status_label = ctk.CTkLabel(
            self.status_card,
            text="● READY",
            font=("Segoe UI", 32, "bold"),
            text_color="#22c55e"
        )

        self.status_label.pack(pady=(0, 22))

        self.start_button = ctk.CTkButton(
            self.sidebar,
            text="START TRACKING",
            height=64,
            corner_radius=18,
            fg_color="#2563eb",
            hover_color="#1d4ed8",
            font=("Segoe UI", 18, "bold"),
            command=self.start_tracking
        )

        self.start_button.pack(fill="x", padx=24, pady=(28, 14))

        self.stop_button = ctk.CTkButton(
            self.sidebar,
            text="STOP TRACKING",
            height=64,
            corner_radius=18,
            fg_color="#dc2626",
            hover_color="#b91c1c",
            font=("Segoe UI", 18, "bold"),
            command=self.stop_tracking
        )

        self.stop_button.pack(fill="x", padx=24)

        self.sense_card = ctk.CTkFrame(
            self.sidebar,
            fg_color="#111827",
            corner_radius=24,
            border_width=1,
            border_color="#16345f"
        )

        self.sense_card.pack(fill="x", padx=24, pady=28)

        self.sense_title = ctk.CTkLabel(
            self.sense_card,
            text="CURSOR SENSITIVITY",
            font=("Segoe UI", 15, "bold"),
            text_color="#ffffff"
        )

        self.sense_title.pack(pady=(22, 18))

        self.slider = ctk.CTkSlider(
            self.sense_card,
            from_=0.5,
            to=4.0,
            number_of_steps=35,
            progress_color="#38bdf8",
            button_color="#38bdf8",
            button_hover_color="#7dd3fc",
            command=self.update_slider
        )

        self.slider.set(1.8)

        self.slider.pack(fill="x", padx=28)

        self.slider_value = ctk.CTkLabel(
            self.sense_card,
            text="1.8x",
            font=("Segoe UI", 32, "bold"),
            text_color="#38bdf8"
        )

        self.slider_value.pack(pady=(16, 22))

        self.analytics_card = ctk.CTkFrame(
            self.sidebar,
            fg_color="#111827",
            corner_radius=24,
            border_width=1,
            border_color="#16345f"
        )

        self.analytics_card.pack(fill="x", padx=24)

        self.analytics_title = ctk.CTkLabel(
            self.analytics_card,
            text="LIVE ANALYTICS",
            font=("Segoe UI", 15, "bold"),
            text_color="#38bdf8"
        )

        self.analytics_title.pack(pady=(22, 14))

        self.info_text = ctk.CTkLabel(
            self.analytics_card,
            text=(
                "Tracking Engine : OFF\n"
                "Blink Detection : READY\n"
                "Calibration : WAITING\n"
                "\n"
                "SPACE  → Pause\n"
                "R      → Recalibrate\n"
                "ESC    → Exit"
            ),
            justify="left",
            font=("Consolas", 14),
            text_color="#cbd5e1"
        )

        self.info_text.pack(pady=(0, 22), padx=22)

        self.enterprise_badge = ctk.CTkFrame(
            self.sidebar,
            fg_color="#101827",
            corner_radius=18,
            border_width=1,
            border_color="#16345f"
        )

        self.enterprise_badge.pack(fill="x", padx=24, pady=26)

        self.badge_text = ctk.CTkLabel(
            self.enterprise_badge,
            text="AI ENTERPRISE EDITION",
            font=("Segoe UI", 15, "bold"),
            text_color="#38bdf8"
        )

        self.badge_text.pack(pady=14)

        self.main_frame = ctk.CTkFrame(
            self,
            fg_color="#090d16"
        )

        self.main_frame.pack(side="right", fill="both", expand=True)

        self.topbar = ctk.CTkFrame(
            self.main_frame,
            height=95,
            fg_color="#111827",
            corner_radius=24,
            border_width=1,
            border_color="#16345f"
        )

        self.topbar.pack(fill="x", padx=22, pady=22)

        self.top_title = ctk.CTkLabel(
            self.topbar,
            text="LIVE AI TRACKING DASHBOARD",
            font=("Segoe UI", 32, "bold"),
            text_color="#ffffff"
        )

        self.top_title.pack(side="left", padx=32, pady=22)

        self.top_status = ctk.CTkLabel(
            self.topbar,
            text="● ACTIVE",
            font=("Segoe UI", 18, "bold"),
            text_color="#22c55e"
        )

        self.top_status.pack(side="right", padx=32)

        self.camera_wrapper = ctk.CTkFrame(
            self.main_frame,
            fg_color="#090d16"
        )

        self.camera_wrapper.pack(fill="both", expand=True, padx=22, pady=(0, 20))

        self.camera_frame = ctk.CTkFrame(
            self.camera_wrapper,
            fg_color="#111827",
            corner_radius=30,
            border_width=1,
            border_color="#1e40af"
        )

        self.camera_frame.pack(fill="both", expand=True)

        self.camera_title = ctk.CTkLabel(
            self.camera_frame,
            text="Neural Camera Feed",
            font=("Segoe UI", 28, "bold"),
            text_color="#ffffff"
        )

        self.camera_title.pack(pady=(24, 16))

        self.camera_label = ctk.CTkLabel(
            self.camera_frame,
            text=""
        )

        self.camera_label.pack(expand=True, pady=(0, 26))

        self.bottom_bar = ctk.CTkFrame(
            self.main_frame,
            height=55,
            fg_color="#111827",
            corner_radius=18,
            border_width=1,
            border_color="#16345f"
        )

        self.bottom_bar.pack(fill="x", padx=22, pady=(0, 18))

        self.footer = ctk.CTkLabel(
            self.bottom_bar,
            text="FaceMouse AI • Neural Vision System • Real-Time Computer Vision",
            font=("Segoe UI", 13),
            text_color="#94a3b8"
        )

        self.footer.pack(pady=14)

    def update_slider(self, value):

        self.slider_value.configure(
            text=f"{value:.1f}x"
        )

        self.tracker.sensitivity = float(value)

    def start_tracking(self):

        if not self.tracking:

            self.tracking = True

            self.status_label.configure(
                text="● RUNNING",
                text_color="#22c55e"
            )

            self.top_status.configure(
                text="● TRACKING",
                text_color="#22c55e"
            )

            self.info_text.configure(
                text=(
                    "Tracking Engine : ACTIVE\n"
                    "Blink Detection : ENABLED\n"
                    "Calibration : RUNNING\n"
                    "\n"
                    "SPACE  → Pause\n"
                    "R      → Recalibrate\n"
                    "ESC    → Exit"
                )
            )

            self.tracker.start()

    def stop_tracking(self):

        if self.tracking:

            self.tracking = False

            self.status_label.configure(
                text="● STOPPED",
                text_color="#ef4444"
            )

            self.top_status.configure(
                text="● OFFLINE",
                text_color="#ef4444"
            )

            self.info_text.configure(
                text=(
                    "Tracking Engine : OFF\n"
                    "Blink Detection : READY\n"
                    "Calibration : WAITING\n"
                    "\n"
                    "SPACE  → Pause\n"
                    "R      → Recalibrate\n"
                    "ESC    → Exit"
                )
            )

            self.tracker.stop()

    def update_preview(self):

        frame = self.tracker.latest_frame

        if frame is not None:

            image = Image.fromarray(frame)

            image = image.resize((1120, 720))

            photo = ImageTk.PhotoImage(image=image)

            self.camera_label.configure(image=photo)
            self.camera_label.image = photo

        self.after(30, self.update_preview)