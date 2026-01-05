import requests

def check_leaked(password):
    # First 5 chars hashed (HaveIBeenPwned API)
    sha1 = requests.get(f"https://api.pwnedpasswords.com/range/{password.encode().hexdigest()[:10].upper()}").text
    
    # Check if our password is in breaches
    count = 0
    for line in sha1.splitlines():
        if line.split(':')[0] == password.encode().hexdigest()[10:].upper():
            count = line.split(':')[1]
            break
    
    if count == 0:
        return f"✅ SAFE! Your password not found in breaches."
    else:
        return f"🚨 BREACHED {count} times! Change NOW!"

# Test it
pwd = input("Check password: ")
print(check_leaked(pwd))
