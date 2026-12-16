import requests
import json
def check_user(nick, site="github"):
    try:
        r=requests.get(f"https://api.{site}.com/users/{nick}")
        if r.status_code==200:
            data=r.json()
            return {
                "nick": nick,
                "site": site,
                "name": data["name"],
                "city": data["location"],
                "repos": data["public_repos"]
            }
        else:
            return None
    except:
        return None
def check_all(*nicks):
    results=[]
    for nick in nicks:
        result=check_user(nick)
        if result:
            results.append(result)
    return results
all_results=check_all("torvalds", "gvanrossum", "phantom_echo_00")
print(all_results)
with open("results.json", "w") as file:
    json.dump(all_results, file, ensure_ascii=False, indent=4)
print("сохранено в results.json")
with open("results.json", "r") as file:
    loaded=json.load(file)
for user in loaded:
    if user["repos"] >20:
        print("много репо:" , user["name"], "-", user["repos"])
