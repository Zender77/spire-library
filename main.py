import re
import requests

def fetch_all_cards():
    url = "https://spire-codex.com/api/cards"
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    return []

def clean_description(text):
    if not text:
        return ""
    cleaned = re.sub(r"\[/?[a-zA-Z0-9_]+\]", "", text)
    return cleaned.replace("\n", " ")

def display_card(card):
    print("-" * 40)
    print(f"Name: {card.get('name')} | Cost: {card.get('cost')} | Color: {card.get('color')}")
    print(f"Type: {card.get('type')} | Rarity: {card.get('rarity')}")
    print(f"Description: {clean_description(card.get('description'))}")
    keywords = card.get("keywords") or []
    print(f"Keywords: {', '.join(keywords) if keywords else 'None'}")
    print("-" * 40)

if __name__ == "__main__":
    cards = fetch_all_cards()
    print(f"Loaded {len(cards)} cards.")
    if cards:
        display_card(cards[0])