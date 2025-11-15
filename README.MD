# 🔐 Password Leak Checker  
### Real-Time Data Breach Detection Using the Pwned Passwords API

This Python tool checks whether a password has appeared in known data breaches — **without ever sending the actual password online**.  
It uses the `k-anonymity` principle from the *Have I Been Pwned* API to ensure complete privacy.

Ideal for:
- Cybersecurity demos  
- Password auditing  
- Coding tutorials  
- Real-world Python projects  

---

## ⚙️ Features
- ✔ Checks if a password appears in global breach databases  
- ✔ Uses SHA-1 hashing (locally)  
- ✔ Only sends first 5 characters of the hash → **your password stays private**  
- ✔ Runs in a loop until you type `exit`  
- ✔ Clean, simple, and beginner-friendly code  

---

## 🚀 How It Works
1. User enters a password  
2. Password is hashed using SHA-1  
3. Only the **first 5 characters** of the hash are sent to the API  
4. The API returns hash suffixes of leaked passwords  
5. Local script checks if the full hash matches  

If there’s a match → password is **LEAKED**  
If not → password is **SAFE**

---

## 📦 Requirements
Install required packages:
```bash
pip install requests
```

## ▶️ Running the Script
```bash
python password_checker.py
```
You can test any password.
Type exit to close the program.
