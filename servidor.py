import socket
import hashlib
from cryptography.hazmat.primitives import padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

# Parâmetros acordados
KEY = b'0123456789abcdef0123456789abcdef' # 32 bytes para AES-256
PORT = 12001

def remover_padding(data):
    unpadder = padding.PKCS7(128).unpadder()
    return unpadder.update(data) + unpadder.finalize()

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind(('', PORT))
sock.settimeout(30)

print(f"Servidor aguardando mensagens na porta {PORT}...")

while True:
    try:
        data, addr = sock.recvfrom(4096)
        
        # Fatiamento: IV (16 bytes) + Ciphertext + Hash (32 bytes)
        iv = data[:16]
        hash_recebido = data[-32:]
        ciphertext = data[16:-32]
        
        # 1. Verificar Integridade (SHA-256)
        hash_calculado = hashlib.sha256(ciphertext).digest()
        
        if hash_calculado != hash_recebido:
            print(f"ALERTA: Integridade violada de {addr}! Mensagem descartada.")
            continue

        # 2. Descriptografar
        cipher = Cipher(algorithms.AES(KEY), modes.CBC(iv))
        decryptor = cipher.decryptor()
        msg_padded = decryptor.update(ciphertext) + decryptor.finalize()
        
        msg_final = remover_padding(msg_padded)
        print(f"Mensagem Segura de {addr}: {msg_final.decode('utf-8')}")
    except socket.timeout:
        print("Timeout: Servidor fechando...")
        break