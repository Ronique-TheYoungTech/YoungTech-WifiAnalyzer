import subprocess
import platform
import re


def run_command(command):
    """Runs a shell command and returns the output."""
    try:
        result = subprocess.check_output(command, shell=True, text=True)
        return result
    except subprocess.CalledProcessError:
        return "Error running command."


def scan_wifi_windows():
    """Scans available WiFi networks on Windows."""
    print("\n🔍 Scanning WiFi networks...\n")
    output = run_command("netsh wlan show networks mode=bssid")

    networks = []
    current_network = {}

    for line in output.split("\n"):
        line = line.strip()

        # SSID
        ssid_match = re.match(r"SSID\s+\d+\s+:\s+(.*)", line)
        if ssid_match:
            if current_network:
                networks.append(current_network)
            current_network = {"SSID": ssid_match.group(1)}

        # Signal Strength
        signal_match = re.match(r"Signal\s+:\s+(.*)", line)
        if signal_match and current_network:
            current_network["Signal"] = signal_match.group(1)

        # Channel
        channel_match = re.match(r"Channel\s+:\s+(.*)", line)
        if channel_match and current_network:
            current_network["Channel"] = channel_match.group(1)

    if current_network:
        networks.append(current_network)

    return networks


def display_results(networks):
    print("📡 WiFi Networks Detected:\n")
    if not networks:
        print("No networks found.")
        return

    for net in networks:
        print(f"SSID: {net.get('SSID', 'Unknown')}")
        print(f"Signal Strength: {net.get('Signal', 'Unknown')}")
        print(f"Channel: {net.get('Channel', 'Unknown')}")
        print("-" * 40)


def main():
    print("==============================================")
    print("     Young Tech WiFi Analyzer v1 (Windows)    ")
    print("==============================================")

    if platform.system() != "Windows":
        print("❌ This version only works on Windows.")
        return

    networks = scan_wifi_windows()
    display_results(networks)

    print("\n✅ Scan Complete.")
    print("==============================================")

if __name__ == "__main__":
    main()