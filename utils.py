from pwdlib import PasswordHash
pwd_hash = PasswordHash.recommended()

def hash_password (password:str):
    return pwd_hash.hash(password)

def verify_password(plain_password, hash_password):
    return pwd_hash.verify(plain_password, hash_password)