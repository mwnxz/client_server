import socket
import threading

def recieve_messages(client_socket):
    while True:
        try:
            data = client_socket.recv(1024)
            if not data:
                break
            print('\nRecieved:', data.decode('utf-8'))
            print("Your message: ", end="")
        except:
            break

def send_messages(client_socket):
    while True:
        message = input('Your message: ')
        if message.lower() == 'exit':
            break
        client_socket.send(message.encode('utf-8'))
    
    client_socket.close()

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect(('127.0.0.1', 5000))

receive_thread = threading.Thread(target=recieve_messages, args=(client_socket,))
receive_thread.start()

send_messages(client_socket)