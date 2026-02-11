# Firebird to Google Sheets Auto-Sync 🚀

Automated solution for synchronizing Firebird database data to Google Sheets.

## 📁 File Configuration

### 1. `config.json`
Update this file with your specific database details, table names, and Google Sheet information.
- `db_path`: The absolute path to your `.FDB` file.
- `spreadsheet_name`: The name of your Google Sheet.
- `sheet_name`: The specific tab within the spreadsheet.

### 2. `credentials.json`
This file allows the script to access your Google Sheet securely.
- Go to [Google Cloud Console](https://console.cloud.google.com/).
- After enabling the API, click the **Side Menu** -> **IAM & Admin** -> **Service Accounts**.
- Create a **Service Account**.
- Create and download a **JSON Key**.
- Rename the downloaded file to `credentials.json` and place it in the root folder.

---

## ⚙️ Initial Setup Guide

Follow these steps to get the sync running for the first time:

1. **Enable Google APIs**:
   - Search for **Google Cloud Console** and log in.
   - Create a **New Project**.
   - Navigate to **APIs & Services** -> **Enable APIs and Services**.
   - Search for and enable both **Google Sheets API** and **Google Drive API**.

2. **Configure Service Account**:
   - In the Side Menu, go to **IAM & Admin** -> **Service Accounts**.
   - Copy the email address of the service account you created (it looks like `account@project-id.iam.gserviceaccount.com`).

3. **Share Google Sheet**:
   - Open your target Google Sheet.
   - Click **Share** (top right).
   - Paste the service account email and set the role to **Editor**.

4. **Initialize App**:
   - Run `dist\firebird_to_gsheet.exe` once to ensure everything is connected correctly.

5. **Automate with Windows Task Scheduler**:
   - Open **Task Scheduler** from the Windows Start menu.
   - Click **Create Task** (not Basic Task).
   - **General**: Enter a name (e.g., "Firebird to Google Sheets Sync").
   - **Triggers**: Click **New**, choose your desired schedule (e.g., Daily at 5:00 PM), and click **OK**.
   - **Actions**: Click **New**, select **Start a program**, browse and select the `run_sync.bat` file, and click **OK**.
   - Click **OK** to save the task.

---

## 📝 Logs & Monitoring

- **Success Log**: `sync_log.txt` - Records successful syncs with timestamps.
- **Error Log**: `sync_errors.log` - Records any failures with detailed error messages.

---

## 🛠️ Manual Operations

### Manual Sync
You can trigger a sync at any time by:
- Double-clicking `run_sync.bat`.
- Running `python firebird_to_gsheet.py` in the terminal.

### View/Edit Schedule
Open Task Scheduler (`taskschd.msc`) to modify the sync time or disable the task.

---

## 📂 File Reference

- `firebird_to_gsheet.py` - Core logic for data extraction and upload.
- `run_sync.bat` - Execution wrapper for Task Scheduler.
- `config.json` - Sync settings and database paths.
- `credentials.json` - Security key for Google API.
- `setup_schedule.ps1` - PowerShell tool to automate Windows task creation.
- `dist/` - Contains the compiled `.exe` version.

---

## 🧹 Cleanup & Uninstallation

### Cleaning Up Temporary Files
The EXE version extracts temporary Python libraries to run. Usually, these are deleted automatically, but if you want to clear them manually:
1. Press `Win + R`, type `%TEMP%`, and press Enter.
2. Look for folders starting with `_MEI` and delete them.

### Removing Build Files
If you see a `build/` folder or a `.spec` file, these are temporary files created during the EXE compilation process. You can safely delete them to save space; only the `dist/` folder is required to run the EXE.

### Complete Uninstallation
To completely remove this tool from your system:
1. **Remove Task**: Open **Task Scheduler**, find the "Firebird to Google Sheets Sync" task, right-click and **Delete**.
2. **Delete Folder**: Delete the entire `AutoScript` folder from your computer.
