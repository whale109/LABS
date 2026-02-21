main_folder = "lab_data"

if not os.path.exists(main_folder):
    os.mkdir(main_folder)

os.makedirs("lab_data/input", exist_ok=True)
os.makedirs("lab_data/output", exist_ok=True)
os.makedirs("lab_data/logs", exist_ok=True)

print("Folders created.")
