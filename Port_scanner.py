import socket
import threading
import tkinter as tk
from tkinter import messagebox, scrolledtext, ttk

# === Core Scanner Class with detailed comments ===
class PortScanner:
    def __init__(self, target):
        """
        Initialize the scanner with a target IP.
        """
        self.target = target
        self.open_ports = []

    def scan_port(self, port):
        """
        Attempt to connect to a single port.
        If successful, add port to open_ports list.
        """
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.settimeout(0.5)
                result = s.connect_ex((self.target, port))
                if result == 0:
                    self.open_ports.append(port)
        except Exception as e:
            # We silently ignore errors, but you could log if needed
            pass

    def run_scan(self, port_range):
        """
        Run scan over a range of ports using threading.
        Resets open_ports before starting.
        """
        threads = []
        self.open_ports = []
        for port in port_range:
            t = threading.Thread(target=self.scan_port, args=(port,))
            threads.append(t)
            t.start()
        for t in threads:
            t.join()
        return self.open_ports


# === CLI Menu with comments ===
def run_cli():
    scanner = None
    while True:
        print("\n=== PORT SCANNER MENU ===")
        print("1. Set Target IP")
        print("2. Start Port Scan")
        print("3. Show Open Ports")
        print("4. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            target = input("Enter target IP: ")
            scanner = PortScanner(target)
            print(f"[+] Target set to {target}")
        elif choice == "2":
            if not scanner:
                print("[-] Set a target IP first!")
                continue
            print("[*] Scanning ports 20–1024...")
            scanner.run_scan(range(20, 1025))
            print("[+] Scan complete.")
        elif choice == "3":
            if not scanner:
                print("[-] No scan results available.")
            else:
                print("Open Ports:", scanner.open_ports)
        elif choice == "4":
            print("Exiting CLI mode. Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")


# === Enhanced GUI with ttk styling and progress indicator ===
def run_gui():
    def start_scan():
        ip = entry_ip.get().strip()
        if not ip:
            messagebox.showerror("Input Error", "Please enter a valid IP address.")
            return

        # Disable scan button to prevent multiple clicks
        btn_scan.config(state=tk.DISABLED)
        output.delete(1.0, tk.END)
        output.insert(tk.END, f"Starting scan on {ip}...\n")
        gui.update()  # Refresh GUI to show message immediately

        scanner = PortScanner(ip)

        def scan_and_display():
            results = scanner.run_scan(range(20, 1025))
            output.insert(tk.END, f"\nScan complete! Open ports:\n")
            if results:
                for port in results:
                    output.insert(tk.END, f"Port {port} is OPEN\n")
            else:
                output.insert(tk.END, "No open ports found.\n")
            btn_scan.config(state=tk.NORMAL)

        # Run scanning in a separate thread to keep GUI responsive
        threading.Thread(target=scan_and_display, daemon=True).start()

    # Setup GUI window
    gui = tk.Tk()
    gui.title("Port Scanner Tool")
    gui.geometry("450x450")
    gui.resizable(False, False)

    # Use ttk styles for modern widgets
    style = ttk.Style(gui)
    style.theme_use('clam')

    # IP input section
    frame_input = ttk.Frame(gui, padding=10)
    frame_input.pack(fill=tk.X)

    ttk.Label(frame_input, text="Target IP Address:", font=('Segoe UI', 11)).pack(side=tk.LEFT, padx=5)
    entry_ip = ttk.Entry(frame_input, width=25, font=('Segoe UI', 11))
    entry_ip.pack(side=tk.LEFT, padx=5)
    entry_ip.focus()

    # Scan button
    btn_scan = ttk.Button(gui, text="Start Scan", command=start_scan)
    btn_scan.pack(pady=15)

    # Scrollable output box
    output = scrolledtext.ScrolledText(gui, width=55, height=20, font=('Consolas', 10))
    output.pack(padx=10, pady=10)

    # Run the GUI loop
    gui.mainloop()


# === Main launcher ===
if __name__ == "__main__":
    print("Choose Interface Mode:")
    print("1. Command Line Interface (CLI)")
    print("2. Graphical User Interface (GUI)")
    mode = input("Enter your choice (1 or 2): ").strip()

    if mode == "1":
        run_cli()
    elif mode == "2":
        run_gui()
    else:
        print("Invalid choice. Exiting.")
