Nome: Ana Rosimeire Ferreira da Silva
Curso: Análise e Desenvolvimento de Sistemas 
Disciplina: Tecnologia da Informação




# 🛡️ Trabalho Prático: Comunicação Segura com Sockets UDP

Este projeto implementa um sistema de **Cliente/Servidor** em Python   

 em **Confidencialidade** (AES-256) e **Integridade** (SHA-256) sobre o protocolo UDP.

## 🛠️ Requisitos e Tecnologias

* **Linguagem:** Python 3
* **Protocolo:** Sockets UDP (`AF_INET`, `SOCK_DGRAM`)
* **Segurança:** Biblioteca `cryptography` (módulo `hazmat`) e `hashlib`.

## 📂 Estrutura do Pacote de Dados

O cliente envia um único datagrama concatenado para o servidor:
| IV (16 bytes) | Ciphertext (Variável) | Hash SHA-256 (32 bytes) |
| :--- | :--- | :--- |

---

## 🚀 Como Executar

1. **Instale a dependência:**
```bash
pip install cryptography

```


2. **Rode o Servidor (Escuta na porta 12000):**
Abra o VS Code e execute no terminal:
```bash
python servidor.py

```


3. **Rode o Cliente (Envio de mensagem):**
Abra um **segundo terminal** no VS Code e execute:
```bash
python cliente.py

```



---

## 🔍 Funcionalidades Implementadas

* **Padding PKCS7:** Garante que a mensagem seja múltiplo de 16 bytes para o AES.
* **AES-256-CBC:** Criptografia simétrica com chave de 32 bytes e IV aleatório.
* **SHA-256 Integrity:** O servidor recalcula o hash do ciphertext. Se houver divergência, a mensagem é descartada por suspeita de alteração.
* **Unpadding:** Recuperação da mensagem original em texto claro após a validação.

---

