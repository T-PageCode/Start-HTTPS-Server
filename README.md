# Start-HTTPS-Server 🔒

一个基于 Python 的本地 HTTPS 服务器一键启动工具。  
**无需安装 Python，双击即用，自动生成受信证书，告别浏览器安全警告。**

---

## 📦 下载与安装

1. 下载本仓库提供的 **`Start-HTTPS-Server.exe`**。
2. 下载 **`mkcert.exe`**（用于自动生成本地受信的 SSL 证书）。
3. **重要：** 请将 `Start-HTTPS-Server.exe` 和 `mkcert.exe` 放在**同一个文件夹**内。

---

## 🚀 使用方法

1. 双击运行 `Start-HTTPS-Server.exe`。
2. 弹窗中会自动填入当前目录路径（默认端口 `3009`）。
3. 点击绿色的 **“启动 HTTPS 服务”** 按钮。
4. 程序会自动检测证书（如果没有，会自动生成并安装）。
5. 控制台（CMD）会提示 **服务已启动**。
6. 在浏览器中访问 `https://localhost:3009` 即可预览文件。
7. 需要停止服务时，按 **`Ctrl + C`** 即可。

---

## ⚠️ 注意事项

1. **Tkinter 依赖**：本工具基于 Python 的 `tkinter` 库开发图形界面。如果双击后没有任何反应或报错，请检查系统是否安装了 Python 并启用了 `tkinter`。
2. **证书管理**：工具首次运行时会自动调用同目录下的 `mkcert.exe` 生成证书。如果不想每次生成，可直接保留生成的 `.pem` 证书文件。
3. **端口占用**：如果提示端口被占用，请在弹窗中更改端口号（如 `8080`、`8848` 等）后重试。

---

## 🛠 开发者须知

项目基于 Python 原生库开发（`http.server`, `ssl`, `tkinter`），无外部依赖。
如需重新打包 `.exe`，请确保 `mkcert.exe` 与脚本在同一目录，并使用以下 PyInstaller 命令：

```bash
pyinstaller --onefile --add-data "mkcert.exe;." Start-HTTPS-Server.py
