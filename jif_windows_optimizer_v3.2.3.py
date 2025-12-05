import os
import shutil
import psutil
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import ctypes
import sys
import glob

# 版本号
VERSION = "v3.2.3"

# 语言配置（默认英语）
LANGUAGES = {
    "en": {
        "title": "Windows Optimizer " + VERSION,
        "one_click_opt": "One-Click Optimization",
        "custom_clean": "Custom Cleanup",
        "memory_boost": "Boost Memory",
        "settings": "Settings",
        "language": "Language",
        "english": "English",
        "chinese": "Chinese",
        "confirm": "Confirm",
        "cancel": "Cancel",
        "clean_cache": "Clean System Cache",
        "clean_temp": "Clean Temp Files",
        "clean_recycle_bin": "Clean Recycle Bin",
        "select_folder": "Select Folder to Clean",
        "clean_selected": "Clean Selected Folder",
        "optimization_done": "Optimization completed successfully!",
        "memory_boost_done": "Memory boosted successfully! Freed up: {:.2f} GB",
        "cleaning": "Cleaning in progress...",
        "error": "Error",
        "permission_denied": "Permission denied! Please run as administrator.",
        "select_folder_first": "Please select a folder first!",
        "cleanup_done": "Cleanup completed! Freed up: {:.2f} MB",
        "system": "System",
        "custom": "Custom"
    },
    "zh": {
        "title": "Windows 优化工具 " + VERSION,
        "one_click_opt": "一键优化",
        "custom_clean": "自定义清理",
        "memory_boost": "内存加速",
        "settings": "设置",
        "language": "语言",
        "english": "英语",
        "chinese": "中文",
        "confirm": "确认",
        "cancel": "取消",
        "clean_cache": "清理系统缓存",
        "clean_temp": "清理临时文件",
        "clean_recycle_bin": "清理回收站",
        "select_folder": "选择要清理的文件夹",
        "clean_selected": "清理选中文件夹",
        "optimization_done": "优化完成！",
        "memory_boost_done": "内存加速完成！释放内存：{:.2f} GB",
        "cleaning": "清理中...",
        "error": "错误",
        "permission_denied": "权限不足！请以管理员身份运行。",
        "select_folder_first": "请先选择文件夹！",
        "cleanup_done": "清理完成！释放空间：{:.2f} MB",
        "system": "系统",
        "custom": "自定义"
    }
}

class WindowsOptimizer:
    def __init__(self, root):
        self.root = root
        self.current_lang = "en"  # 默认英语
        self.lang = LANGUAGES[self.current_lang]
        
        # 设置窗口
        self.root.title(self.lang["title"])
        self.root.geometry("600x400")
        self.root.resizable(False, False)
        
        # 检查管理员权限
        self.is_admin = self.check_admin()
        
        # 创建UI
        self.create_ui()
        
    def check_admin(self):
        """检查是否以管理员身份运行"""
        try:
            return ctypes.windll.shell32.IsUserAnAdmin()
        except:
            return False
    
    def switch_language(self, lang_code):
        """切换语言"""
        self.current_lang = lang_code
        self.lang = LANGUAGES[lang_code]
        self.root.title(self.lang["title"])
        self.update_ui_text()
    
    def update_ui_text(self):
        """更新UI文本"""
        # 按钮文本更新
        self.one_click_btn.config(text=self.lang["one_click_opt"])
        self.custom_clean_btn.config(text=self.lang["custom_clean"])
        self.memory_boost_btn.config(text=self.lang["memory_boost"])
        self.settings_btn.config(text=self.lang["settings"])
        
        # 自定义清理区域
        self.clean_cache_var.set(self.lang["clean_cache"])
        self.clean_temp_var.set(self.lang["clean_temp"])
        self.clean_recycle_bin_var.set(self.lang["clean_recycle_bin"])
        self.select_folder_btn.config(text=self.lang["select_folder"])
        self.clean_selected_btn.config(text=self.lang["clean_selected"])
        
        # 设置窗口文本（如果存在）
        if hasattr(self, 'lang_label'):
            self.lang_label.config(text=self.lang["language"])
            self.english_radio.config(text=self.lang["english"])
            self.chinese_radio.config(text=self.lang["chinese"])
            self.confirm_btn.config(text=self.lang["confirm"])
            self.cancel_btn.config(text=self.lang["cancel"])
    
    def create_ui(self):
        """创建主界面"""
        # 主框架
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # 功能按钮区域
        btn_frame = ttk.Frame(main_frame)
        btn_frame.pack(fill=tk.X, pady=10)
        
        self.one_click_btn = ttk.Button(btn_frame, text=self.lang["one_click_opt"], 
                                       command=self.one_click_optimization, width=20)
        self.one_click_btn.grid(row=0, column=0, padx=5, pady=5)
        
        self.custom_clean_btn = ttk.Button(btn_frame, text=self.lang["custom_clean"], 
                                          command=self.show_custom_clean, width=20)
        self.custom_clean_btn.grid(row=0, column=1, padx=5, pady=5)
        
        self.memory_boost_btn = ttk.Button(btn_frame, text=self.lang["memory_boost"], 
                                          command=self.boost_memory, width=20)
        self.memory_boost_btn.grid(row=0, column=2, padx=5, pady=5)
        
        self.settings_btn = ttk.Button(btn_frame, text=self.lang["settings"], 
                                      command=self.show_settings, width=20)
        self.settings_btn.grid(row=1, column=1, padx=5, pady=5)
        
        # 自定义清理区域（默认隐藏）
        self.custom_frame = ttk.LabelFrame(main_frame, text=self.lang["system"])
        self.custom_frame.pack(fill=tk.X, pady=10, padx=20)
        self.custom_frame.pack_forget()
        
        # 系统清理选项
        self.clean_cache_var = tk.StringVar(value=self.lang["clean_cache"])
        self.clean_cache_check = ttk.Checkbutton(self.custom_frame, textvariable=self.clean_cache_var)
        self.clean_cache_check.pack(anchor=tk.W, padx=10, pady=2)
        
        self.clean_temp_var = tk.StringVar(value=self.lang["clean_temp"])
        self.clean_temp_check = ttk.Checkbutton(self.custom_frame, textvariable=self.clean_temp_var)
        self.clean_temp_check.pack(anchor=tk.W, padx=10, pady=2)
        
        self.clean_recycle_var = tk.StringVar(value=self.lang["clean_recycle_bin"])
        self.clean_recycle_check = ttk.Checkbutton(self.custom_frame, textvariable=self.clean_recycle_var)
        self.clean_recycle_check.pack(anchor=tk.W, padx=10, pady=2)
        
        # 自定义文件夹清理
        custom_folder_frame = ttk.LabelFrame(main_frame, text=self.lang["custom"])
        custom_folder_frame.pack(fill=tk.X, pady=10, padx=20)
        custom_folder_frame.pack_forget()
        
        self.folder_path = tk.StringVar()
        self.folder_entry = ttk.Entry(custom_folder_frame, textvariable=self.folder_path, state="readonly")
        self.folder_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=10, pady=5)
        
        self.select_folder_btn = ttk.Button(custom_folder_frame, text=self.lang["select_folder"], 
                                           command=self.select_folder)
        self.select_folder_btn.pack(side=tk.LEFT, padx=5, pady=5)
        
        self.clean_selected_btn = ttk.Button(custom_folder_frame, text=self.lang["clean_selected"], 
                                            command=self.clean_selected_folder)
        self.clean_selected_btn.pack(side=tk.LEFT, padx=5, pady=5)
        
        # 状态标签
        self.status_label = ttk.Label(main_frame, text="")
        self.status_label.pack(pady=20)
    
    def show_custom_clean(self):
        """显示自定义清理界面"""
        self.custom_frame.pack(fill=tk.X, pady=10, padx=20)
    
    def show_settings(self):
        """显示设置窗口"""
        settings_win = tk.Toplevel(self.root)
        settings_win.title(self.lang["settings"])
        settings_win.geometry("300x150")
        settings_win.resizable(False, False)
        settings_win.transient(self.root)
        settings_win.grab_set()
        
        # 语言设置
        self.lang_label = ttk.Label(settings_win, text=self.lang["language"])
        self.lang_label.pack(pady=10)
        
        lang_var = tk.StringVar(value=self.current_lang)
        
        self.english_radio = ttk.Radiobutton(settings_win, text=self.lang["english"], 
                                            variable=lang_var, value="en")
        self.english_radio.pack(anchor=tk.W, padx=50)
        
        self.chinese_radio = ttk.Radiobutton(settings_win, text=self.lang["chinese"], 
                                            variable=lang_var, value="zh")
        self.chinese_radio.pack(anchor=tk.W, padx=50)
        
        # 按钮
        btn_frame = ttk.Frame(settings_win)
        btn_frame.pack(pady=10)
        
        self.confirm_btn = ttk.Button(btn_frame, text=self.lang["confirm"], 
                                     command=lambda: [self.switch_language(lang_var.get()), 
                                                     settings_win.destroy()])
        self.confirm_btn.grid(row=0, column=0, padx=10)
        
        self.cancel_btn = ttk.Button(btn_frame, text=self.lang["cancel"], 
                                    command=settings_win.destroy)
        self.cancel_btn.grid(row=0, column=1, padx=10)
    
    def select_folder(self):
        """选择要清理的文件夹"""
        folder = filedialog.askdirectory()
        if folder:
            self.folder_path.set(folder)
    
    def calculate_folder_size(self, folder_path):
        """计算文件夹大小（MB）"""
        total_size = 0
        try:
            for dirpath, dirnames, filenames in os.walk(folder_path):
                for f in filenames:
                    fp = os.path.join(dirpath, f)
                    if os.path.exists(fp):
                        total_size += os.path.getsize(fp)
        except Exception as e:
            pass
        return total_size / (1024 * 1024)
    
    def delete_files(self, file_patterns):
        """删除指定模式的文件"""
        freed_space = 0
        for pattern in file_patterns:
            for file_path in glob.glob(pattern):
                try:
                    if os.path.isfile(file_path):
                        freed_space += os.path.getsize(file_path)
                        os.remove(file_path)
                    elif os.path.isdir(file_path):
                        shutil.rmtree(file_path, ignore_errors=True)
                except Exception as e:
                    pass
        return freed_space / (1024 * 1024)
    
    def clean_system_cache(self):
        """清理系统缓存"""
        # 临时文件路径
        temp_paths = [
            os.path.join(os.environ.get('TEMP', ''), '*'),
            os.path.join(os.environ.get('TMP', ''), '*'),
            os.path.join(os.environ.get('USERPROFILE', ''), 'AppData\\Local\\Temp\\*'),
            'C:\\Windows\\Temp\\*'
        ]
        
        # 回收站路径
        recycle_bin_path = os.path.join(os.environ.get('SYSTEMDRIVE', 'C:'), '$Recycle.Bin\\*')
        
        freed_space = 0
        # 清理临时文件
        freed_space += self.delete_files(temp_paths)
        # 清理回收站
        freed_space += self.delete_files([recycle_bin_path])
        
        return freed_space
    
    def clean_selected_folder(self):
        """清理选中的文件夹"""
        folder = self.folder_path.get()
        if not folder:
            messagebox.showwarning(self.lang["error"], self.lang["select_folder_first"])
            return
        
        if not self.is_admin:
            messagebox.showerror(self.lang["error"], self.lang["permission_denied"])
            return
        
        self.status_label.config(text=self.lang["cleaning"])
        self.root.update_idletasks()
        
        # 计算清理前大小
        before_size = self.calculate_folder_size(folder)
        # 删除文件夹内所有文件
        freed_space = self.delete_files([os.path.join(folder, '*')])
        
        self.status_label.config(text=self.lang["cleanup_done"].format(freed_space))
        messagebox.showinfo("Info", self.lang["cleanup_done"].format(freed_space))
    
    def one_click_optimization(self):
        """一键智能优化"""
        if not self.is_admin:
            messagebox.showerror(self.lang["error"], self.lang["permission_denied"])
            return
        
        self.status_label.config(text=self.lang["cleaning"])
        self.root.update_idletasks()
        
        # 清理系统缓存和临时文件
        freed_space = self.clean_system_cache()
        # 内存加速
        self.boost_memory(show_message=False)
        
        self.status_label.config(text=self.lang["optimization_done"])
        messagebox.showinfo("Info", f"{self.lang['optimization_done']}\n{self.lang['cleanup_done'].format(freed_space)}")
    
    def boost_memory(self, show_message=True):
        """内存加速"""
        try:
            # 获取清理前内存使用
            mem = psutil.virtual_memory()
            before_free = mem.available / (1024 * 1024 * 1024)
            
            # 调用Windows API清理内存
            ctypes.windll.psapi.EmptyWorkingSet(ctypes.windll.kernel32.GetCurrentProcess())
            
            # 获取清理后内存使用
            mem = psutil.virtual_memory()
            after_free = mem.available / (1024 * 1024 * 1024)
            freed = after_free - before_free
            
            if show_message:
                self.status_label.config(text=self.lang["memory_boost_done"].format(freed))
                messagebox.showinfo("Info", self.lang["memory_boost_done"].format(freed))
                
        except Exception as e:
            messagebox.showerror(self.lang["error"], str(e))

if __name__ == "__main__":
    # 检查依赖
    try:
        import psutil
    except ImportError:
        print("请先安装依赖：pip install psutil")
        sys.exit(1)
    
    root = tk.Tk()
    app = WindowsOptimizer(root)
    root.mainloop()
