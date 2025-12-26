import imapclient

# 🔁 Replace with your actual Gmail address and App Password
email = "aishwaryakarthikeyan26@gamil.com"
password = "oxopkbmebnbnawrc"  # no spaces, all lowercase

try:
    imap = imapclient.IMAPClient("imap.gmail.com", ssl=True)
    imap.login(email, password)
    print("✅ Login successful! IMAP is working.")
    imap.logout()
except Exception as e:
    print(f"❌ Error: {e}")
