# jif_windows_optimizer_v3.2.3
Windows Optimizer v3.2.3
A lightweight, open-source Windows optimization tool built with Python. It helps clean redundant files, free up system memory, and customize cleanup tasks — all through a simple GUI. Supports English (default) and Chinese language switching.
🌟 Key Features
One-Click Optimization: Automatically clean system cache, temporary files, and Recycle Bin + boost memory in one step.
Custom Cleanup: Manually select cleanup targets (cache/temp/Recycle Bin) or choose specific folders to scan and delete files.
Memory Boost: Free up unused RAM with a single click using Windows API integration.
Multi-Language Support: Switch between English and Chinese via the Settings menu.
Admin Privilege Detection: Ensures required permissions for system-level file cleanup.
📋 Prerequisites
Operating System: Windows 7/8/10/11 (32-bit or 64-bit)
Python: 3.6 or higher (with pip enabled)
🚀 Installation & Setup
Option 1: Run via Batch File (Recommended)
Clone this repository or download the source code as a ZIP file.
Extract the files to a folder of your choice.
Double-click run_optimizer.bat (no manual setup required!):
The batch file will:
Check if Python and pip are installed.
Automatically install/update the required psutil library.
Launch the tool with administrator privileges (mandatory for system file cleanup).
Option 2: Manual Setup
Install the required dependency:
pip install psutil

Run the Python script as administrator (right-click → "Run as administrator"):
python windows_optimizer_v3.2.3.py

📖 How to Use
1. One-Click Optimization
Click the "One-Click Optimization" button to:
Clean system cache (Windows Temp, User Temp, AppData Local Temp).
Empty the Recycle Bin.
Boost available memory.
A pop-up will confirm completion and show the amount of freed disk space.
2. Custom Cleanup
Click "Custom Cleanup" to expand advanced options:
Check/uncheck targets (e.g., "Clean System Cache", "Clean Temp Files").
Use "Select Folder to Clean" to choose a custom directory, then click "Clean Selected Folder" to delete its contents.
3. Memory Boost
Click "Boost Memory" to instantly free up unused RAM. A pop-up will show the amount of memory released.
4. Switch Language
Click "Settings" → Select your preferred language (English/Chinese) → Click "Confirm".
The UI will update immediately with your chosen language.
⚠️ Important Notes
Run as Administrator: System-level cleanup (e.g., Windows Temp folder) requires admin privileges. The tool will warn you if permissions are missing.
Data Safety: The tool only deletes non-essential files (cache, temp files, Recycle Bin contents). It will not modify personal documents or system-critical files.
Folder Cleanup: When using "Custom Folder Cleanup", ensure you select the correct directory — all files in the folder will be permanently deleted.
🛠️ Technical Details
Libraries Used:
tkinter: Built-in GUI framework for the user interface.
psutil: For system memory management and process handling.
os/shutil/glob: For file/directory operations and cleanup.
ctypes: To call Windows API (memory boosting, admin privilege check).
Version: v3.2.3
📌 Known Limitations
Does not support cleaning browser-specific cache (Chrome/Firefox/Edge) yet.
Folder cleanup deletes all files in the selected directory (no file type filtering).
🤝 Contributing
Contributions are welcome! Feel free to:
Fork the repository.
Create a feature branch (git checkout -b feature/your-feature).
Commit your changes (git commit -m 'Add a new feature').
Push to the branch (git push origin feature/your-feature).
Open a Pull Request.
📄 License
This project is licensed under the MIT License — see the LICENSE file for details.
❓ Troubleshooting
"Permission Denied" Error: Ensure you run the tool as administrator.
"psutil Not Found": Re-run run_optimizer.bat or install manually with pip install psutil.
Python Not Detected: Install Python and check "Add Python to PATH" during installation.

Made with ❤️ for Windows users. Feel free to star this repo if you find it useful!
