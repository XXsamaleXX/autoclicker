import pyautogui
import tkinter as tk
import threading

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Samalex Clicker")
        self.geometry("700x500")
        self.resizable(False, False)
        self.config(bg="black")
        self.is_running = False
        self.speed = 0
        self.create_widgets()
    
    def create_widgets(self):
        main_label = tk.Label(self, text="Samalex Clicker", font=("Arial", 30))
        main_label.config(bg="black", fg="white")
        main_label.pack(pady=20)

        self.click_speed_entry = tk.Entry(self, width=64, font=("Arial", 16))
        self.click_speed_entry.pack(anchor="w", padx=20, pady=30)
        self.click_speed_entry.insert(0, "Скорость нажатия(например 0.15)...")
        
        button_frame = tk.Frame(self)
        button_frame.config(bg="black")
        button_frame.pack(fill="x", pady=40)

        button_start = tk.Button(button_frame, width=25, text="Старт", font=("Arial", 16), command=self.start_clicker)
        button_start.pack(side="left", padx=20, pady=40)

        button_stop = tk.Button(button_frame, width=25, text="Стоп", font=("Arial", 16), command=self.stop_clicker)
        button_stop.pack(side="right", padx=20, pady=40)
        
        self.status = tk.Label(self, text="Остановлен", font=("Arial", 36))
        self.status.config(bg="black", fg="white")
        self.status.pack()


    def set_speed(self):
        try:
            self.speed = float(self.click_speed_entry.get())
        except Exception as e:
            print(e)
            self.speed = 0
    
    def clicker(self):
        pyautogui.sleep(2)
        
        while self.is_running:
            pyautogui.click()
            pyautogui.sleep(float(self.speed))

    def start_clicker(self):
        if not self.is_running:
            self.set_speed()
            if not self.speed == 0:
                self.is_running = True
                self.thread = threading.Thread(target=self.clicker, daemon=True)
                self.thread.start()
   
                self.status.config(text="Запущен")

    def stop_clicker(self):
        self.is_running = False

        self.status.config(text="Остановлен")

def main():
    app = App()
    app.mainloop()

if __name__ == '__main__':
    main()

