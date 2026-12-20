import socket
url=input("введи ссылку:").replace("https://", "").replace("http://", "").split("/")[0]
try:
    ip=socket.gethostbyname(url)
    print(f"домен {url} существует")
    print(f"IP: {ip}")
except:
    print(f"домен {url} не найден или недоступен")
