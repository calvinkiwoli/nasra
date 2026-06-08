import socket

HOST = '127.0.0.1'  # Server IP (localhost for testing)
PORT = 65432         # Must match server port

def start_client():
    """Connect to server and communicate."""
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    try:
        client.connect((HOST, PORT))
        print(f"[CONNECTED] Connected to server at {HOST}:{PORT}")
        
        while True:
            # Get user input
            message = input("Enter message (or 'quit' to exit): ").strip()
            
            if message.lower() == 'quit':
                print("[DISCONNECTING] Closing connection...")
                break
            
            if not message:
                continue
            
            # Send message to server
            client.sendall(message.encode('utf-8'))
            
            # Receive response from server
            response = client.recv(4096).decode('utf-8')
            print(f"[SERVER RESPONSE] {response}")
            
    except ConnectionRefusedError:
        print(f"[ERROR] Could not connect to {HOST}:{PORT}. Is the server running?")
    except KeyboardInterrupt:
        print("\n[DISCONNECTED] Client stopped.")
    finally:
        client.close()

if __name__ == "__main__":
    start_client()