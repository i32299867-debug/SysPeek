import tkinter as tk
import platform
import cpuinfo
import shutil
import psutil

GIB = 1024 ** 3

os_name = platform.system()
release = platform.release()

cpu_info = cpuinfo.get_cpu_info()
cpu_name = cpu_info.get("brand_raw")

drive_path = "C:\\" if os_name == "Windows" else "/"
total, used, free = shutil.disk_usage(drive_path)

ram = psutil.virtual_memory()
total_ram = ram.total / GIB
available_ram = ram.available / GIB
used_ram = (ram.total - ram.available) / GIB

LOGOS = {
    "windows": "████ ████\n████ ████\n\n████ ████\n████ ████",
    "arch": "      /\\\n     /  \\\n    /\\   \\\n   /      \\\n  /   ,,   \\\n /   |  |  -\\\n/_-''    ''-_\\",
    "linux": "  .--.\n |o_o |\n |:_/ |\n//   \\ \\",
}


def get_os_display_and_key():
    os_name = platform.system()
    if os_name != "Linux":
        return os_name, os_name.lower()

    try:
        info = platform.freedesktop_os_release()
        display = info.get("PRETTY_NAME") or info.get("NAME") or "Linux"
        distro_id = info.get("ID", "linux").lower()
        return display, distro_id
    except OSError:
        return "Linux", "linux"

os_display, distro_id = get_os_display_and_key()
logo_art = LOGOS.get(distro_id, LOGOS["linux"])

app = tk.Tk()
app.geometry("800x600")
app.title("SysPeek")

lbl_logo = tk.Label(app, text=logo_art, font=("Courier", 14), justify="left")
lbl_logo.pack(pady=8)

lbl1 = tk.Label(app, text=f"OS: {os_display}")
lbl1.pack()

lbl2= tk.Label(app, text=f"release/core: {release}")
lbl2.pack()

lbl3 = tk.Label(app, text=f"CPU: {cpu_name}")
lbl3.pack(pady=12, padx=16)

lbl4 = tk.Label(app, text=f"Storage - Free: {free / GIB:.2f} GiB, Total: {total / GIB:.2f} GiB, Used: {used / GIB:.2f} GiB")
lbl4.pack(pady=12, padx=16)

lbl5 = tk.Label(app, text=f"RAM - available {available_ram:.2f} GiB, used = {used_ram:.2f} GiB, total = {total_ram:.2f} GiB")
lbl5.pack()

app.mainloop()
