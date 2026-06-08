import socket
import threading

HOST = '0.0.0.0'  # Listen on all interfaces
PORT = 65432       # Port to listen on

def handle_client(conn, addr):
    """Handle communication with a connected client."""
    print(f"[NEW CONNECTION] {addr} connected.")
    
    try:
        while True:
            # Receive data from client (buffer size = 4096 bytes)
            data = conn.recv(4096)
            
            if not data:
                print(f"[DISCONNECTED] {addr} disconnected.")
                break
            
            message = data.decode('utf-8')
            print(f"[{addr}] Received: {message}")
            
            # Send response back to client
            response = f"Server received: {message}"
            conn.sendall(response.encode('utf-8'))
            
    except ConnectionResetError:
        print(f"[ERROR] {addr} forcibly disconnected.")
    finally:
        conn.close()

def start_server():
    """Start the TCP server."""
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    # Allow port reuse after restart
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    
    server.bind((HOST, PORT))
    server.listen(5)  # Max 5 queued connections
    print(f"[SERVER STARTED] Listening on {HOST}:{PORT}")
    
    try:
        while True:
            conn, addr = server.accept()
            # Handle each client in a separate thread
            thread = threading.Thread(target=handle_client, args=(conn, addr))
            thread.daemon = True
            thread.start()
            print(f"[ACTIVE CONNECTIONS] {threading.active_count() - 1}")
    except KeyboardInterrupt:
        print("\n[SERVER STOPPED]")
    finally:
        server.close()

if __name__ == "__main__":
    start_server()