import hashlib

text="hellow world"
hash_object=hashlib.sha256(text.encode())
hash_digest=hash_object.hexdigest()
print(hash_digest)