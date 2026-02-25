import socket
import os
import hashlib
from cryptography.hazmat.primitives import padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

# Parâmetros acordados
KEY = b'0123456789abcdef0123456789abcdef'
SERVER_ADDR = ('127.0.0.1', 12001)

def aplicar_padding(data):
    padder = padding.PKCS7(128).padder()
    return padder.update(data) + padder.finalize()

# 1. Entrada do usuário
msg = input("Digite a mensagem secreta: ").encode('utf-8')
msg_padded = aplicar_padding(msg)

# 2. Criptografia (Gerando IV novo para cada envio)
iv = os.urandom(16)
cipher = Cipher(algorithms.AES(KEY), modes.CBC(iv))
encryptor = cipher.encryptor()
ciphertext = encryptor.update(msg_padded) + encryptor.finalize()

# 3. Integridade (SHA-256 do texto cifrado)
hash_obj = hashlib.sha256(ciphertext).digest()

# 4. Envio (Pacote: IV + Ciphertext + Hash)
pacote = iv + ciphertext + hash_obj
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.sendto(pacote, SERVER_ADDR)

print("Mensagem enviada com sucesso!")