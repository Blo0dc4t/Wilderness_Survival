import http.server
import socketserver
import webbrowser
import os
import threading
import time

PORT = 8000

# Find the folder containing this Python script
folder = os.path.dirname(os.path.abspath(__file__))
os.chdir(folder)

# Check the HTML file exists
html_file = os.path.join(folder, "wilderness.html")

if not os.path.exists(html_file):
    print("ERROR: wilderness.html was not found!")
    print("Make sure both files are in the same folder.")
    input("Press Enter to exit...")
    exit()

class Handler(http.server.SimpleHTTPRequestHandler):
    pass

try:
    server = socketserver.TCPServer(("127.0.0.1", PORT), Handler)

    print("\n==============================")
    print("      WILDERNESS SURVIVAL")
    print("==============================")
    print("\nServer successfully started!")
    print(f"Website: http://127.0.0.1:{PORT}/wilderness.html")
    print("\nKeep this window open while playing.")
    print("Press CTRL+C to stop the server.\n")

    threading.Timer(
        1,
        lambda: webbrowser.open(
            f"http://127.0.0.1:{PORT}/wilderness.html"
        )
    ).start()

    server.serve_forever()

except OSError as e:
    print(f"Could not start server: {e}")
    print("Try closing another server using port 8000.")

except KeyboardInterrupt:
    print("\nWilderness server stopped.")

finally:
    if 'server' in locals():
        server.server_close()
