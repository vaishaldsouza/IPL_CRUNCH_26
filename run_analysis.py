import json
import os
import sys

# Reconfigure stdout/stderr to utf-8 to handle emojis in print
sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

notebook_path = r"D:\IPL\IPL_Crunch_26 (2).ipynb"
csv_name = "att_0_1778303821_c3a907.csv"

print(f"[INFO] Reading notebook: {notebook_path}")
with open(notebook_path, "r", encoding="utf-8") as f:
    nb = json.load(f)

# Extract all code from the notebook cells and run it
print("\n[INFO] Extracting and running code cells...")
code_blocks = [
    "# Prepend matplotlib Agg backend config to prevent blocking on plt.show()\nimport matplotlib\nmatplotlib.use('Agg')\n"
]
for cell in nb.get("cells", []):
    if cell.get("cell_type") == "code":
        source_str = "".join(cell.get("source", []))
        if "files.upload()" in source_str:
            source_str = f"CSV_PATH = '{csv_name}'\nprint(f'Local — reading: {{CSV_PATH}}')\ndf = pd.read_csv(CSV_PATH, low_memory=False)\nprint(f'Loaded: {{df.shape[0]:,}} rows x {{df.shape[1]}} columns')\nprint(f'Columns: {{df.columns.tolist()}}')\n"
        if "cfiles.download" in source_str:
            source_str = "import os, zipfile\ncharts = sorted(os.listdir('charts'))\nwith zipfile.ZipFile('IPL_Crunch_26_Charts.zip', 'w') as zf:\n    for c in charts:\n        zf.write(f'charts/{c}')\nprint('Charts saved in ./charts/ — zip at IPL_Crunch_26_Charts.zip')\n"
        code_blocks.append(source_str)

full_script = "\n\n# ==========================================\n\n".join(code_blocks)

script_path = r"D:\IPL\temp_run.py"
with open(script_path, "w", encoding="utf-8") as f:
    f.write(full_script)

print(f"[INFO] Temporary runnable script written to: {script_path}")

print("[INFO] Running the analysis...")
import subprocess
env = os.environ.copy()
env["PYTHONIOENCODING"] = "utf-8"
result = subprocess.run([sys.executable, script_path], capture_output=True, text=True, env=env, encoding="utf-8")

print("\n--- Standard Output ---")
try:
    print(result.stdout)
except UnicodeEncodeError:
    print(result.stdout.encode('utf-8', errors='replace').decode(sys.stdout.encoding or 'utf-8', errors='replace'))

if result.stderr:
    print("\n--- Standard Error ---")
    try:
        print(result.stderr)
    except UnicodeEncodeError:
        print(result.stderr.encode('utf-8', errors='replace').decode(sys.stderr.encoding or 'utf-8', errors='replace'))

# Clean up temp run script
if os.path.exists(script_path):
    os.remove(script_path)
    print("[INFO] Cleaned up temporary runner script.")

print("\n[INFO] Process completed.")
