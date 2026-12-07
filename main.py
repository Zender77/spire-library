import requests

def inspect_cards():
    url = "https://spire-codex.com/api/cards"
    response = requests.get(url)
    
    print("Status Code:", response.status_code)
    
    if response.status_code == 200:
        cards = response.json()
        print("Total cards found:", len(cards))
        print("First card data:", cards[0])
    else:
        print("Failed to fetch data:", response.text)

if __name__ == "__main__":
    inspect_cards()