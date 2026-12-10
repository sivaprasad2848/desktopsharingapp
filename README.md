Test Across Two Computers (Same Wi-Fi / LAN)
Find the Host computer's local IP address:

Windows: Open Command Prompt and run ipconfig → look for IPv4 Address (e.g., 192.168.1.42).

macOS / Linux: Open Terminal and run ifconfig or ip a → look for the inet address starting with 192.168.x.x or 10.0.x.x.

Update viewer.py on the Viewer computer:
Change line 7 in viewer.py from 127.0.0.1 to the Host's IP address:"# desktopsharingapp"
HOST_IP = "192.168.1.42" # Use your Host's actual IP
Run both scripts:

Run python host.py on the Host computer first.

Run python viewer.py on the Viewer computer second.

Verification: The Viewer computer displays the Host's screen in real time.
