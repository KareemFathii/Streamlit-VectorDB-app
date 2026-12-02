import hashlib


def generate_id(text):
    return hashlib.md5(text.encode()).hexdigest()

def generate_payload(text):
    return {"text": text}
