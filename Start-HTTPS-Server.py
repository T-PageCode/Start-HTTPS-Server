import os
import subprocess
import ssl
import tkinter as tk
from tkinter import messagebox
from http.server import HTTPServer, SimpleHTTPRequestHandler

CERT_FILE = '127.0.0.1+2.pem'
KEY_FILE = '127.0.0.1+2-key.pem'
MKCERT_EXE = 'mkcert.exe'

def ensure_certificate():
    if os.path.exists(CERT_FILE) and os.path.exists(KEY_FILE):
        return True
    
    print("🔐 检测到未安装本地证书，正在自动生成...")
    if not os.path.exists(MKCERT_EXE):
        print(f"❌ 错误：找不到 {MKCERT_EXE}，请将 mkcert.exe 放在同目录下。")
        return False

    try:
        subprocess.run([MKCERT_EXE, '-install'], check=True)
        subprocess.run([MKCERT_EXE, '127.0.0.1', 'localhost', '192.168.0.8'], check=True)
        print("✅ 证书生成成功！")
        return True
    except Exception as e:
        print(f"❌ 证书生成失败: {e}")
        return False

class CustomHandler(SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

def start_https_server(directory, port):
    try:
        os.chdir(directory)
    except FileNotFoundError:
        print(f"❌ 错误：找不到指定的路径：{directory}")
        return

    if not ensure_certificate():
        return

    server = HTTPServer(('0.0.0.0', port), CustomHandler)
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.load_cert_chain(CERT_FILE, KEY_FILE)
    server.socket = context.wrap_socket(server.socket, server_side=True)

    print(f"\n✅ 服务已启动！")
    print(f"📂 共享路径: {directory}")
    print(f"🔒 访问地址: https://localhost:{port}")
    print(f"💡 按 Ctrl+C 停止服务\n")
    server.serve_forever()

def open_config_window():
    root = tk.Tk()
    root.title("HTTPS 服务一键启动器")
    root.geometry("400x250")

    tk.Label(root, text="请输入要共享的文件夹路径：", font=("Arial", 10)).pack(pady=10)
    path_entry = tk.Entry(root, width=50)
    path_entry.insert(0, os.getcwd())
    path_entry.pack(pady=5)

    tk.Label(root, text="请输入端口号（例如 3009）：", font=("Arial", 10)).pack(pady=10)
    port_entry = tk.Entry(root, width=20)
    port_entry.insert(0, "3009")
    port_entry.pack(pady=5)

    def on_submit():
        path = path_entry.get().strip()
        port_str = port_entry.get().strip()
        if not path or not port_str:
            messagebox.showerror("错误", "路径和端口不能为空！")
            return
        try:
            port = int(port_str)
        except ValueError:
            messagebox.showerror("错误", "请输入有效的端口号（纯数字）！")
            return
        
        root.destroy()
        start_https_server(path, port)

    tk.Button(root, text="启动 HTTPS 服务", command=on_submit, bg="#4CAF50", fg="white", width=20, height=2).pack(pady=20)
    root.mainloop()

if __name__ == '__main__':
    open_config_window()