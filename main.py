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

def find_cards_by_name(cards, query):
    query_lower = query.strip().lower()
    exact_matches = [c for c in cards if c.get("name", "").lower() == query_lower]
    if exact_matches:
        return exact_matches
    return [c for c in cards if query_lower in c.get("name", "").lower()]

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

def browse_by_keyword(cards, keyword_query):
    query_lower = keyword_query.strip().lower()
    matches = []
    for card in cards:
        keywords = [k.lower() for k in (card.get("keywords") or [])]
        if query_lower in keywords:
            matches.append(card)
    return matches

def inspect_single_card(cards, selected):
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

def main():
    print("Fetching Slay the Spire 2 card database...")
    cards = fetch_all_cards()
    if not cards:
        print("Failed to load cards from the API.")
        return
    print(f"Loaded {len(cards)} cards.")

    while True:
        print("\n=== Slay the Spire 2 Card Codex ===")
        print("1. Search card by name (view keywords & synergies)")
        print("2. Browse all cards with a specific keyword")
        print("3. Exit")
        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            search = input("Enter card name: ")
            matches = find_cards_by_name(cards, search)
            if not matches:
                print(f"No card found matching '{search}'.")
            elif len(matches) == 1:
                inspect_single_card(cards, matches[0])
            else:
                print(f"\nMultiple cards matched '{search}':")
                for idx, card in enumerate(matches, start=1):
                    print(f"{idx}. {card.get('name')} ({card.get('color')} - {card.get('type')})")
                pick = input("Enter number to inspect: ").strip()
                if pick.isdigit() and 1 <= int(pick) <= len(matches):
                    inspect_single_card(cards, matches[int(pick) - 1])
                else:
                    print("Invalid selection.")
        elif choice == "2":
            kw = input("Enter keyword (e.g., Sly, Exhaust, Innate): ")
            kw_matches = browse_by_keyword(cards, kw)
            print(f"\nFound {len(kw_matches)} cards with keyword '{kw.strip()}':")
            for card in kw_matches:
                print(f" - {card.get('name')} ({card.get('color')}, {card.get('cost')} energy): {clean_description(card.get('description'))}")
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()