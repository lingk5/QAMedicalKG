import json
import os
import subprocess
import sys
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk


if getattr(sys, "frozen", False):
    APP_DIR = Path(sys.executable).resolve().parent
    ROOT_DIR = APP_DIR
    CONFIG_PATH = APP_DIR / "codex_proxy_config.json"
else:
    APP_DIR = Path(__file__).resolve().parent
    ROOT_DIR = APP_DIR.parents[0]
    CONFIG_PATH = APP_DIR / "codex_proxy_config.json"
DEFAULT_HOST = "127.0.0.1"
DEFAULT_PORT = "7890"
DEFAULT_SCHEME = "http"
DEFAULT_MODE = "desktop"
NO_PROXY_VALUE = "localhost,127.0.0.1,::1"


def candidate_codex_paths():
    local_app_data = os.environ.get("LOCALAPPDATA", "")
    candidates = []
    if local_app_data:
        candidates.append(
            Path(local_app_data)
            / "Packages"
            / "OpenAI.Codex_2p2nqsd0c76g0"
            / "LocalCache"
            / "Local"
            / "OpenAI"
            / "Codex"
            / "bin"
            / "codex.exe"
        )
    which_path = shutil_which("codex.exe")
    if which_path:
        candidates.append(Path(which_path))
    return [str(path) for path in candidates if path.exists()]


def shutil_which(binary_name):
    for raw_dir in os.environ.get("PATH", "").split(os.pathsep):
        if not raw_dir:
            continue
        candidate = Path(raw_dir) / binary_name
        if candidate.exists():
            return str(candidate)
    return ""


def load_config():
    if CONFIG_PATH.exists():
        try:
            return json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            pass

    detected = candidate_codex_paths()
    return {
        "codex_path": detected[0] if detected else "",
        "host": DEFAULT_HOST,
        "port": DEFAULT_PORT,
        "scheme": DEFAULT_SCHEME,
        "mode": DEFAULT_MODE,
    }


def save_config(data):
    CONFIG_PATH.parent.mkdir(parents=True, exist_ok=True)
    CONFIG_PATH.write_text(
        json.dumps(data, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


class CodexProxyApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Codex 代理启动器")
        self.root.geometry("620x360")
        self.root.resizable(False, False)

        config = load_config()

        self.codex_path_var = tk.StringVar(value=config.get("codex_path", ""))
        self.host_var = tk.StringVar(value=config.get("host", DEFAULT_HOST))
        self.port_var = tk.StringVar(value=config.get("port", DEFAULT_PORT))
        self.scheme_var = tk.StringVar(value=config.get("scheme", DEFAULT_SCHEME))
        self.mode_var = tk.StringVar(value=config.get("mode", DEFAULT_MODE))
        self.status_var = tk.StringVar(value="准备就绪")

        self.build_ui()

    def build_ui(self):
        frame = ttk.Frame(self.root, padding=18)
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text="Codex 可执行文件").grid(row=0, column=0, sticky="w", pady=(0, 8))
        codex_entry = ttk.Entry(frame, textvariable=self.codex_path_var, width=62)
        codex_entry.grid(row=1, column=0, sticky="we", padx=(0, 8))
        ttk.Button(frame, text="浏览", command=self.browse_codex).grid(row=1, column=1, sticky="we")
        ttk.Button(frame, text="自动检测", command=self.detect_codex).grid(row=1, column=2, sticky="we", padx=(8, 0))

        ttk.Label(frame, text="代理地址").grid(row=2, column=0, sticky="w", pady=(18, 8))

        proxy_row = ttk.Frame(frame)
        proxy_row.grid(row=3, column=0, columnspan=3, sticky="we")
        ttk.Combobox(
            proxy_row,
            textvariable=self.scheme_var,
            values=("http", "https", "socks5"),
            state="readonly",
            width=8,
        ).pack(side="left")
        ttk.Label(proxy_row, text="://").pack(side="left", padx=4)
        ttk.Entry(proxy_row, textvariable=self.host_var, width=20).pack(side="left")
        ttk.Label(proxy_row, text=":").pack(side="left", padx=4)
        ttk.Entry(proxy_row, textvariable=self.port_var, width=10).pack(side="left")

        ttk.Label(frame, text="启动模式").grid(row=4, column=0, sticky="w", pady=(18, 8))
        mode_row = ttk.Frame(frame)
        mode_row.grid(row=5, column=0, columnspan=3, sticky="w")
        ttk.Radiobutton(mode_row, text="桌面 App", variable=self.mode_var, value="desktop").pack(side="left", padx=(0, 18))
        ttk.Radiobutton(mode_row, text="CLI 终端", variable=self.mode_var, value="cli").pack(side="left")

        tips = (
            "说明：这个工具只会给它启动出来的 Codex 进程附加代理环境变量，"
            "不会改系统全局代理。默认适合 127.0.0.1:7890。"
        )
        ttk.Label(frame, text=tips, wraplength=560, foreground="#444").grid(
            row=6, column=0, columnspan=3, sticky="w", pady=(20, 16)
        )

        buttons = ttk.Frame(frame)
        buttons.grid(row=7, column=0, columnspan=3, sticky="we")
        ttk.Button(buttons, text="保存配置", command=self.on_save).pack(side="left")
        ttk.Button(buttons, text="打开配置文件", command=self.open_config_file).pack(side="left", padx=8)
        ttk.Button(buttons, text="启动 Codex", command=self.launch_codex).pack(side="right")

        status = ttk.Label(frame, textvariable=self.status_var, foreground="#1f5f99")
        status.grid(row=8, column=0, columnspan=3, sticky="w", pady=(18, 0))

        frame.columnconfigure(0, weight=1)

    def browse_codex(self):
        file_path = filedialog.askopenfilename(
            title="选择 codex.exe",
            filetypes=[("Codex 可执行文件", "codex.exe"), ("可执行文件", "*.exe"), ("所有文件", "*.*")],
        )
        if file_path:
            self.codex_path_var.set(file_path)
            self.status_var.set("已选择 Codex 路径")

    def detect_codex(self):
        detected = candidate_codex_paths()
        if detected:
            self.codex_path_var.set(detected[0])
            self.status_var.set("已自动检测到 Codex")
        else:
            self.status_var.set("没有自动找到 Codex，请手动选择")
            messagebox.showwarning("未找到 Codex", "没有自动找到 codex.exe，请手动选择。")

    def validate_inputs(self):
        codex_path = self.codex_path_var.get().strip()
        host = self.host_var.get().strip()
        port = self.port_var.get().strip()
        scheme = self.scheme_var.get().strip()

        if not codex_path or not Path(codex_path).exists():
            raise ValueError("请先选择有效的 codex.exe 路径。")
        if not host:
            raise ValueError("代理主机不能为空。")
        if not port.isdigit():
            raise ValueError("代理端口必须是数字。")
        if scheme not in {"http", "https", "socks5"}:
            raise ValueError("代理类型必须是 http、https 或 socks5。")

        return codex_path, host, port, scheme

    def current_config(self):
        codex_path, host, port, scheme = self.validate_inputs()
        return {
            "codex_path": codex_path,
            "host": host,
            "port": port,
            "scheme": scheme,
            "mode": self.mode_var.get(),
        }

    def on_save(self):
        try:
            config = self.current_config()
            save_config(config)
            self.status_var.set(f"配置已保存到 {CONFIG_PATH}")
            messagebox.showinfo("保存成功", f"配置已保存到：\n{CONFIG_PATH}")
        except ValueError as exc:
            messagebox.showerror("参数有误", str(exc))

    def open_config_file(self):
        CONFIG_PATH.parent.mkdir(parents=True, exist_ok=True)
        if not CONFIG_PATH.exists():
            save_config(load_config())
        os.startfile(str(CONFIG_PATH))

    def launch_codex(self):
        try:
            config = self.current_config()
            save_config(config)
        except ValueError as exc:
            messagebox.showerror("参数有误", str(exc))
            return

        proxy_url = f"{config['scheme']}://{config['host']}:{config['port']}"
        env = os.environ.copy()
        for key in ("HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY", "http_proxy", "https_proxy", "all_proxy"):
            env[key] = proxy_url
        env["NO_PROXY"] = NO_PROXY_VALUE
        env["no_proxy"] = NO_PROXY_VALUE

        command = [config["codex_path"]]
        if config["mode"] == "desktop":
            command.append("app")

        try:
            subprocess.Popen(command, env=env, cwd=str(ROOT_DIR))
            self.status_var.set(f"已通过代理 {proxy_url} 启动 Codex")
        except OSError as exc:
            messagebox.showerror("启动失败", f"无法启动 Codex：\n{exc}")


def main():
    root = tk.Tk()
    style = ttk.Style()
    if "vista" in style.theme_names():
        style.theme_use("vista")
    CodexProxyApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
