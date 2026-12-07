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

def find_card_by_name(cards, query):
    query_lower = query.strip().lower()
    for card in cards:
        if card.get("name", "").lower() == query_lower:
            return card
    return None

def find_shared_keyword_cards(cards, target_card):
    target_keywords = set(target_card.get("keywords") or [])
    if not target_keywords:
        return []
    
    matches = []
    for card in cards:
        if card.get("id") == target_card.get("id"):
            continue
        card_keywords = set(card.get("keywords") or [])
        if target_keywords & card_keywords:
            matches.append(card)
    return matches

def get_power_names(card):
    powers = card.get("powers_applied") or []
    return {p.get("power") for p in powers if p.get("power")}

def find_synergy_cards(cards, target_card, excluded_ids):
    target_color = target_card.get("color")
    target_powers = get_power_names(target_card)
    target_tags = set(target_card.get("tags") or [])
    
    synergies = []
    for card in cards:
        card_id = card.get("id")
        if card_id == target_card.get("id") or card_id in excluded_ids:
            continue
        
        card_color = card.get("color")
        if card_color not in (target_color, "colorless"):
            continue
        
        reasons = []
        shared_powers = target_powers & get_power_names(card)
        if shared_powers:
            reasons.append(f"Shares power: {', '.join(shared_powers)}")
        
        shared_tags = target_tags & set(card.get("tags") or [])
        if shared_tags:
            reasons.append(f"Shares tag: {', '.join(shared_tags)}")
            
        if target_card.get("energy_gain") and card.get("energy_gain"):
            reasons.append("Both generate energy")
            
        if target_card.get("cards_draw") and card.get("cards_draw"):
            reasons.append("Both draw cards")
        
        if reasons:
            synergies.append((card, "; ".join(reasons)))
            
    return synergies

if __name__ == "__main__":
    cards = fetch_all_cards()
    print(f"Loaded {len(cards)} cards.")
    
    search = input("Enter a card name to inspect: ")
    selected = find_card_by_name(cards, search)
    
    if selected:
        display_card(selected)
        
        shared = find_shared_keyword_cards(cards, selected)
        print(f"\nFound {len(shared)} cards sharing keywords with {selected.get('name')}:")
        for match in shared:
            print(f" - {match.get('name')} ({match.get('color')}) | Keywords: {', '.join(match.get('keywords') or [])}")
        
        shared_ids = {c.get("id") for c in shared}
        synergies = find_synergy_cards(cards, selected, shared_ids)
        print(f"\nFound {len(synergies)} synergy cards for {selected.get('name')}:")
        for card, reason in synergies:
            print(f" - {card.get('name')} ({card.get('color')}) | {reason}")
    else:
        print(f"No card found matching '{search}'.")