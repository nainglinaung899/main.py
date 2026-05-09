import core
import os

# ၁။ အရင်ဆုံး Device Key ကို ထုတ်ယူမယ်
my_key = core.get_system_key()

# ၂။ Key မရှိသေးတဲ့သူတွေအတွက် Screen မှာ ပြပေးမယ်
os.system('clear')
print(f"\n[+] Your Device Key: {my_key}")
print("[!] Please add this key to Google Sheet first.\n")

# ၃။ ပြီးမှ ပရိုဂရမ်ကို စတင် Run မယ်
try:
    core.main()
except Exception as e:
    print(f"Error: {e}")
  
