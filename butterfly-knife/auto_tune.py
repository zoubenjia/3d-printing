#!/usr/bin/env python3
"""
Stringing auto-tuning script for Ender-3 V3 SE via OctoPrint.
1. Slice stringing test model with current params
2. Upload & print
3. Wait for completion
4. Move printhead away, take photo
5. Return photo path for analysis
"""
import json, os, time, subprocess, shutil, sys
import requests
from PIL import Image
from bed_check import check_bed_clear

OCTO_URL = "http://192.168.4.43:5000"
API_KEY = os.environ.get("OCTOPRINT_API_KEY", "")
HEADERS = {"X-Api-Key": API_KEY}
HEADERS_JSON = {"X-Api-Key": API_KEY, "Content-Type": "application/json"}
ORCA = "/Applications/OrcaSlicer.app/Contents/MacOS/OrcaSlicer"
BASE_DIR = "/Users/zoubenjia/personal-projects/3d/butterfly-knife"
SNAPSHOT_URL = "http://192.168.4.43:5001/snapshot"


def update_params(retract_len, retract_speed, travel_speed, temp=220):
    """Update machine and process configs with new params."""
    # Machine config - retraction
    with open(f"{BASE_DIR}/machine.json") as f:
        mcfg = json.load(f)
    mcfg["retraction_length"] = [str(retract_len)]
    mcfg["retraction_speed"] = [str(retract_speed)]
    with open(f"{BASE_DIR}/machine_tune.json", "w") as f:
        json.dump(mcfg, f, indent=2)

    # Process config
    with open(f"{BASE_DIR}/process_020_nobrim.json") as f:
        pcfg = json.load(f)
    pcfg["reduce_crossing_wall"] = "1"
    pcfg["travel_speed"] = str(travel_speed)
    with open(f"{BASE_DIR}/process_tune.json", "w") as f:
        json.dump(pcfg, f, indent=2)

    # Filament config - temperature
    with open(f"{BASE_DIR}/filament.json") as f:
        fcfg = json.load(f)
    fcfg["nozzle_temperature"] = [str(temp)]
    fcfg["nozzle_temperature_initial_layer"] = [str(temp)]
    with open(f"{BASE_DIR}/filament_tune.json", "w") as f:
        json.dump(fcfg, f, indent=2)

    return {
        "retract_len": retract_len,
        "retract_speed": retract_speed,
        "travel_speed": travel_speed,
        "temp": temp,
    }


def slice_test():
    """Slice the stringing test model."""
    out_dir = f"{BASE_DIR}/gcode_tune"
    os.makedirs(out_dir, exist_ok=True)
    # Clean old gcode
    for f in os.listdir(out_dir):
        os.remove(os.path.join(out_dir, f))

    result = subprocess.run(
        [
            ORCA,
            "--load-settings", f"{BASE_DIR}/machine_tune.json;{BASE_DIR}/process_tune.json",
            "--load-filaments", f"{BASE_DIR}/filament_tune.json",
            "--slice", "0",
            "--outputdir", out_dir,
            f"{BASE_DIR}/stringing_test.stl",
        ],
        capture_output=True, text=True, timeout=60
    )
    gcode_files = [f for f in os.listdir(out_dir) if f.endswith(".gcode")]
    if not gcode_files:
        raise RuntimeError(f"Slicing failed: {result.stderr}")
    return os.path.join(out_dir, gcode_files[0])


def upload_and_print(gcode_path, remote_name):
    """Upload gcode and start printing."""
    with open(gcode_path, "rb") as f:
        r = requests.post(
            f"{OCTO_URL}/api/files/local",
            headers={"X-Api-Key": API_KEY},
            files={"file": (remote_name, f)},
            data={"path": "butterfly-knife"},
        )
    r.raise_for_status()

    r = requests.post(
        f"{OCTO_URL}/api/files/local/butterfly-knife/{remote_name}",
        headers=HEADERS_JSON,
        json={"command": "select", "print": True},
    )
    r.raise_for_status()
    print(f"  Started printing: {remote_name}")


def wait_for_print():
    """Wait for print to complete."""
    time.sleep(10)  # initial wait
    while True:
        r = requests.get(f"{OCTO_URL}/api/job", headers=HEADERS)
        data = r.json()
        state = data.get("state", "")
        progress = data.get("progress", {})
        completion = progress.get("completion", 0) or 0
        time_left = progress.get("printTimeLeft", 0) or 0

        if state == "Operational" and completion >= 99.9:
            print("  Print complete!")
            return True
        elif "Error" in state or state == "Closed":
            print(f"  Print error: {state}")
            return False

        print(f"  Progress: {completion:.1f}%, ETA: {time_left}s")
        time.sleep(15)


def take_photo(label):
    """Move printhead away and take photo."""
    # Move printhead to back-right corner, high up
    requests.post(
        f"{OCTO_URL}/api/printer/command",
        headers=HEADERS_JSON,
        json={"commands": ["G1 Z35 F1000", "G1 X200 Y200 F3000"]},
    )
    time.sleep(5)

    # Take snapshot
    r = requests.get(SNAPSHOT_URL, timeout=10)
    photo_path = f"/tmp/stringing_test_{label}.jpg"
    with open(photo_path, "wb") as f:
        f.write(r.content)

    # Rotate 90 degrees (phone is sideways)
    img = Image.open(photo_path)
    img = img.rotate(90, expand=True)
    img.save(photo_path)

    print(f"  Photo saved: {photo_path}")
    return photo_path


def run_test(params, iteration):
    """Run one stringing test iteration."""
    print(f"\n{'='*50}")
    print(f"Iteration {iteration}")
    print(f"  Retraction: {params['retract_len']}mm @ {params['retract_speed']}mm/s")
    print(f"  Travel: {params['travel_speed']}mm/s")
    print(f"  Temperature: {params['temp']}°C")
    print(f"{'='*50}")

    print("\n[0/4] Checking bed is clear...")
    # Move printhead out of the way first
    requests.post(
        f"{OCTO_URL}/api/printer/command",
        headers=HEADERS_JSON,
        json={"commands": ["G1 Z50 F1000", "G1 X200 Y200 F3000"]},
    )
    time.sleep(5)
    is_clear, diff_pct, _ = check_bed_clear()
    if not is_clear:
        print(f"  BED NOT CLEAR! ({diff_pct:.1f}% difference detected)")
        print("  Please remove printed objects before starting a new print.")
        return "BED_NOT_CLEAR"

    print(f"  Bed is clear ({diff_pct:.1f}% diff). Proceeding...")

    print("\n[1/4] Slicing...")
    gcode_path = slice_test()
    print(f"  Done: {gcode_path}")

    print("\n[2/4] Uploading & printing...")
    remote_name = f"string_test_iter{iteration}.gcode"
    upload_and_print(gcode_path, remote_name)

    print("\n[3/4] Waiting for print...")
    success = wait_for_print()
    if not success:
        return None

    print("\n[4/4] Taking photo...")
    photo_path = take_photo(f"iter{iteration}")
    return photo_path


if __name__ == "__main__":
    import sys
    # Default first iteration params
    params = update_params(
        retract_len=float(sys.argv[1]) if len(sys.argv) > 1 else 2.0,
        retract_speed=float(sys.argv[2]) if len(sys.argv) > 2 else 50,
        travel_speed=int(sys.argv[3]) if len(sys.argv) > 3 else 200,
        temp=int(sys.argv[4]) if len(sys.argv) > 4 else 220,
    )
    photo = run_test(params, 1)
    if photo:
        print(f"\nDone! Check photo: {photo}")
