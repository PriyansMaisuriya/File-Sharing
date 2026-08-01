# Import necessary modules
import http.server       # Create HTTP web server
import socket            # Get IP address
import socketserver      # Run the server
import webbrowser        # Open QR code in browser
import pyqrcode          # Generate QR code
from pyqrcode import QRCode
import png               # Save QR code as PNG/SVG
import os                # Work with files and folders


# Server Port
PORT = 8010


# Get the user's OneDrive folder path
desktop = os.path.join(
    os.environ['USERPROFILE'],
    'OneDrive'
)

# Change current directory to OneDrive
os.chdir(desktop)


# Create HTTP request handler
Handler = http.server.SimpleHTTPRequestHandler


# Get the computer hostname
hostname = socket.gethostname()


# Find the local IP address
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.connect(("8.8.8.8", 80))

IP = "http://" + s.getsockname()[0] + ":" + str(PORT)
link = IP


# Generate QR Code for the URL
url = pyqrcode.create(link)

# Save QR Code as SVG file
url.svg("myqr.svg", scale=8)

# Open the QR Code in the default browser
webbrowser.open("myqr.svg")


# Start the HTTP Server
with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print("====================================")
    print("      File Sharing Server")
    print("====================================")
    print("Serving at Port :", PORT)
    print("Open this URL   :", IP)
    print("Or Scan the QR Code")
    print("====================================")

    httpd.serve_forever()