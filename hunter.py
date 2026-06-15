import urllib.request
import urllib.error
import sys
import time

def banner():
    print("=" * 60)
    print("        OSINT USERNAME HUNTER - DIGITAL FOOTPRINT SCANNER       ")
    print("=" * 60)

def scan_username(username):
    # Taranacak popüler platformlar ve URL yapıları
    platforms = {
        "GitHub": f"https://github.com{username}",
        "Reddit": f"https://reddit.com{username}",
        "Medium": f"https://medium.com@{username}",
        "Pinterest": f"https://pinterest.com{username}",
        "Linktree": f"https://linktr.ee{username}"
    }

    print(f"[*] Target Username: {username}")
    print("[*] Scanning social footprints, please wait...\n")
    time.sleep(1)

    for platform, url in platforms.items():
        try:
            # Sitelere bot engeline takılmamak için tarayıcı süsü (User-Agent) veriyoruz
            req = urllib.request.Request(
                url, 
                headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
            )
            
            # Sayfayı açmayı deniyoruz
            with urllib.request.urlopen(req, timeout=5) as response:
                if response.status == 200:
                    print(f"[+] {platform}: FOUND 🟢 -> {url}")
                    
        except urllib.error.HTTPError as e:
            # 404 hatası sayfanın (hesabın) olmadığını gösterir
            if e.code == 404:
                print(f"[-] {platform}: Not Found 🔴")
            else:
                print(f"[?] {platform}: Error/Restricted ({e.code}) 🟡")
        except Exception as e:
            print(f"[?] {platform}: Connection Timeout 🟡")

if __name__ == "__main__":
    banner()
    target = input("Enter target username to scan: ").strip()
    
    if not target:
        print("[-] Error: Username cannot be empty.")
        sys.exit()
        
    print("\n" + "-" * 60)
    scan_username(target)
    print("-" * 60)
    print("[+] OSINT Scan completed successfully!")
