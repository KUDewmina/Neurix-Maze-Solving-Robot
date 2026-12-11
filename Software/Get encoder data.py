import socket
import csv
import threading

ESP32_IP = "172.20.10.2"
ESP32_PORT = 8080

stop_event = threading.Event()


def input_sender(sock: socket.socket):
    print("Type 'kp ki kd' and press Enter to update PID live (e.g. 3.5 0.001 0.2):")
    while not stop_event.is_set():
        try:
            cmd = input().strip()
        except EOFError:
            break
        if not cmd:
            continue
        parts = cmd.split()
        if len(parts) == 3:
            msg = f"PID {parts[0]} {parts[1]} {parts[2]}\n".encode("utf-8")
            try:
                sock.sendall(msg)
                print(f"Sent: {msg.decode().strip()}")
            except OSError as e:
                print("Send error:", e)
                break
        else:
            print("Format: <kp> <ki> <kd>")


sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.settimeout(1.0)

print("Connecting to Micromouse...")

try:
    sock.connect((ESP32_IP, ESP32_PORT))
    print("Connected!")

    sender_thread = threading.Thread(target=input_sender, args=(sock,), daemon=True)
    sender_thread.start()

    with open("micromouse_data.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["time_ms", "left_encoder", "right_encoder"])

        print("Recording... Press Ctrl+C to stop.")
        buffer = ""

        while True:
            try:
                data = sock.recv(1024).decode("utf-8", errors="replace")
                if not data:
                    print("ESP32 disconnected.")
                    break

                buffer += data
                while "\n" in buffer:
                    line, buffer = buffer.split("\n", 1)
                    clean = line.strip()

                    if clean.startswith("ACK "):
                        print("[STM32]", clean)
                        continue

                    values = clean.split(",")
                    if len(values) == 3:
                        writer.writerow(values)
                        file.flush()
                        print(clean)

            except socket.timeout:
                continue

except KeyboardInterrupt:
    print("\nRecording stopped by user.")

except Exception as e:
    print("Error:", e)

finally:
    stop_event.set()
    sock.close()
    print("Socket closed.")
    print("CSV file saved.")