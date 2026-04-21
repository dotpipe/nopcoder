import requests
import hashlib
import os
import time

# =====================================================
# CONFIG
# =====================================================

URL = "https://raw.githubusercontent.com/dotpipe/nopcoder/refs/heads/main/castleway.py"
LOCAL_FILE = "castleway.py"
CHECK_INTERVAL = 30  # seconds (optional auto-check loop)

# =====================================================
# HASHING
# =====================================================

def hash_text(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()

# =====================================================
# FILE IO
# =====================================================

def get_local():
    if not os.path.exists(LOCAL_FILE):
        return ""
    with open(LOCAL_FILE, "r", encoding="utf-8") as f:
        return f.read()

def save_local(content):
    with open(LOCAL_FILE, "w", encoding="utf-8") as f:
        f.write(content)

# =====================================================
# REMOTE FETCH
# =====================================================

def get_remote():
    try:
        r = requests.get(URL, timeout=10)
        r.raise_for_status()
        return r.text
    except Exception as e:
        print("❌ Failed to fetch remote:", e)
        return None

# =====================================================
# COMPARE LOGIC
# =====================================================

def check_for_update():

    print("\n🔍 Checking for updates...")

    remote = get_remote()
    if remote is None:
        return False

    local = get_local()

    remote_hash = hash_text(remote)
    local_hash = hash_text(local)

    print("LOCAL :", local_hash)
    print("REMOTE:", remote_hash)

    if remote_hash == local_hash:
        print("✔ No updates found")
        return False

    print("\n⚠ UPDATE AVAILABLE")

    print("\n--- Preview (first 300 chars) ---\n")
    print(remote[:300])
    print("\n--------------------------------\n")

    choice = input("Update local castleway.py? (y/n): ")

    if choice.lower().strip() == "y":
        save_local(remote)
        print("✔ File updated successfully")
        return True
    else:
        print("❌ Update skipped")
        return False

# =====================================================
# OPTIONAL AUTO LOOP MODE
# =====================================================

def auto_watch():

    print("👀 Watching for updates... (CTRL+C to stop)")

    last_hash = None

    while True:

        remote = get_remote()
        if remote:

            new_hash = hash_text(remote)

            if last_hash is None:
                last_hash = new_hash

            elif new_hash != last_hash:
                print("\n⚠ CHANGE DETECTED ON GITHUB")

                choice = input("Apply update? (y/n): ")

                if choice.lower() == "y":
                    save_local(remote)
                    print("✔ Updated from GitHub")
                    last_hash = new_hash

        time.sleep(CHECK_INTERVAL)

# =====================================================
# MAIN
# =====================================================

if __name__ == "__main__":

    print("=== CASTLEWAY SYNC SYSTEM ===")
    print("1. Check once")
    print("2. Auto watch")

    mode = input("Select mode (1/2): ").strip()

    if mode == "2":
        auto_watch()
    else:
        check_for_update()