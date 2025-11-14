import os, time
from instagrapi import Client

def banner():
    os.system('clear')
    print("\033[1;96m" + "═" * 60)
    print(" " * 15 + "RADHA EXPERIMENT 67")
    print(" " * 18 + "TERMUX SPAM MODE")
    print("═" * 60 + "\033[0m\n")

def login():
    username = input("\033[93m[+] Username\033[0m: ").strip()
    password = input("\033[93m[+] Password\033[0m: ").strip()
    
    cl = Client()
    session_file = "radha_session.json"
    
    if os.path.exists(session_file):
        try:
            cl.load_settings(session_file)
            cl.login(username, password)
            print("\033[92m[+] Session loaded!\033[0m")
            return cl
        except:
            print("\033[91m[!] Fresh login...\033[0m")
    
    try:
        cl.login(username, password)
        cl.dump_settings(session_file)
        print("\033[92m[+] Login done!\033[0m")
        return cl
    except Exception as e:
        print(f"\033[91m[!] Login failed: {e}\033[0m")
        exit()

def spam(cl, thread_id, message, count, delay):
    print(f"\n\033[93mSPAM SHURU...\033[0m")
    print(f"   Thread : {thread_id}")
    print(f"   Msg    : {message}")
    print(f"   Count  : {count}")
    print(f"   Delay  : {delay}s\n")
    print("\033[91mCtrl+C se RUKO!\033[0m")
    print("─" * 50)

    sent = 0
    try:
        for i in range(1, count + 1):
            try:
                cl.direct_send(message, thread_ids=[thread_id])
                sent += 1
                percent = (sent / count) * 100
                bar = "█" * int(percent // 4) + "░" * (25 - int(percent // 4))
                print(f"\r\033[92m[{bar}]\033[0m {sent}/{count} (\033[95m{percent:.1f}%\033[0m)", end="")
                time.sleep(delay)
            except Exception as e:
                print(f"\n\033[91m[!] Failed: {e}\033[0m")
                break
    except KeyboardInterrupt:
        print(f"\n\n\033[91mRUK GAYA: {sent}/{count}\033[0m")
    else:
        print(f"\n\n\033[92mCOMPLETE: {sent}/{count} bheje!\033[0m")

if name == "main":
    banner()
    cl = login()
    
    thread_id = input("\n\033[93m[+] Thread ID\033[0m: ").strip()
    if not thread_id:
        print("\033[91m[!] Thread ID daalo!\033[0m")
        exit()

    message = input("\n\033[93m[+] Message\033[0m: ").strip()
    if not message:
        print("\033[91m[!] Message daalo!\033[0m")
        exit()

    try:
        count = int(input("\n\033[93m[+] Count\033[0m: ").strip())
        if count < 1: raise ValueError
    except:
        print("\033[91m[!] Count >= 1 hona chahiye\033[0m")
        exit()

    try:
        delay = float(input("\n\033[93m[+] Delay (sec)\033[0m: ").strip())
        if delay < 0.3: delay = 0.3
    except:
        delay = 0.5

    print("\n" + "═" * 60)
    spam(cl, thread_id, message, count, delay)
    print("\n\033[96mEXPERIMENT 67 SUCCESSS!\033[0m")