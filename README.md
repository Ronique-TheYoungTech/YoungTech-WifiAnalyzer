# YoungTech WiFi Analyzer

A small Python command-line tool that scans nearby WiFi networks on Windows and lists each network's **SSID**, **signal strength**, and **channel**.

```
==============================================
     Young Tech WiFi Analyzer v1 (Windows)
==============================================

🔍 Scanning WiFi networks...

📡 WiFi Networks Detected:

SSID: ExampleNetwork
Signal Strength: 82%
Channel: 6
----------------------------------------
```

## How it works

1. Runs the built-in Windows command `netsh wlan show networks mode=bssid`.
2. Parses the output line by line with regular expressions, pulling out the SSID, signal and channel for each network.
3. Stores each network as a dictionary and prints a readable summary.

## Requirements

- Windows 10 or 11 with a WiFi adapter
- Python 3

## Usage

```
python yt_wifi_analyzer.py
```

On macOS or Linux the tool exits with a message, since v1 relies on the Windows `netsh` command.

## Why I built it

Crowded WiFi channels are a common cause of slow or unreliable wireless. Seeing which channels nearby networks use is the first step in choosing a cleaner one, which is a routine help desk and small-office networking task.

## Ideas for v2

- Recommend the least crowded 2.4 GHz channel (1, 6 or 11)
- Support Linux (`nmcli`) and macOS
- Export results to CSV

## Notes

Built in November 2025 with AI assistance (Claude Code).

## License

MIT
