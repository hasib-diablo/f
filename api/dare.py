from http.server import BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import json
import random

WEAPONS = ["pistol", "shotgun", "SMG", "sniper rifle", "assault rifle", "melee weapon", "grenade", "M1887", "MP40", "AWM", "Desert Eagle", "Pan"]
ACTIONS = ["win a match", "get a Booyah", "survive until the final zone", "get 3 eliminations", "finish in the top 3", "revive a teammate twice", "land safely and loot quickly", "complete a full match"]
RULES = ["without using a medkit", "without using a vehicle", "without using a scope", "without picking up armor", "while staying with your squad", "using only loot from the first building", "without changing your weapon", "without using grenades", "with no active skill", "without taking a drop"]
MAPS = ["Bermuda", "Purgatory", "Kalahari", "Alpine", "NexTerra", "Solara"]
MODES = ["Battle Royale", "Clash Squad", "Lone Wolf", "Ranked", "Casual"]
ROLES = ["as the squad leader", "as the support player", "as the first player to land", "as the last player to engage", "while protecting your teammate", "while playing aggressively"]
PENALTIES = [
    "If you fail, play your next match with a random weapon.",
    "If you fail, let your squad choose your landing spot next match.",
    "If you fail, use your next match's first weapon only.",
    "If you fail, give your squad a funny victory speech.",
    "If you fail, play one round without using your character skill.",
    "If you fail, let a teammate choose your next loadout.",
    "If you fail, use a different landing location next match.",
    "If you fail, play the next round in support role."
]
CATEGORIES = {
    "solo": ["alone", "without teammates", "as a solo player"],
    "duo": ["with your duo partner", "as a duo", "while supporting your partner"],
    "squad": ["with your full squad", "as a squad", "while helping your teammates"],
    "rank": ["in a ranked match", "in ranked mode", "while protecting your rank"]
}

def make_dare(category=None):
    mode = random.choice(MODES)
    weapon = random.choice(WEAPONS)
    action = random.choice(ACTIONS)
    rule = random.choice(RULES)
    map_name = random.choice(MAPS)
    role = random.choice(ROLES)
    if category in CATEGORIES:
        category_text = random.choice(CATEGORIES[category])
    else:
        category_text = random.choice(["in a Battle Royale match", "in Clash Squad", "in a ranked match", "in any mode"])
    templates = [
        f"On {map_name}, {action} {category_text} using only a {weapon}.",
        f"In {mode}, {action} {role} {rule}.",
        f"On {map_name}, use a {weapon} and {action} {rule}.",
        f"{action.capitalize()} {category_text} {rule} on {map_name}.",
        f"In {mode}, {action} {category_text} and follow this rule: {rule}."
    ]
    return {
        "dare": random.choice(templates),
        "penalty": random.choice(PENALTIES),
        "difficulty": random.choice(["Easy", "Medium", "Hard"]),
        "category": category or "any",
        "map": map_name,
        "mode": mode
    }

class handler(BaseHTTPRequestHandler):
    def send_json(self, status, payload):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_OPTIONS(self):
        self.send_json(200, {"status": "success"})

    def do_GET(self):
        params = parse_qs(urlparse(self.path).query)
        category = params.get("category", [None])[0]
        if category and category.lower() not in ("solo", "duo", "squad", "rank"):
            self.send_json(400, {"status": "error", "message": "category must be solo, duo, squad, or rank"})
            return
        try:
            count = int(params.get("count", ["1"])[0])
        except ValueError:
            self.send_json(400, {"status": "error", "message": "count must be an integer"})
            return
        if count < 1 or count > 50:
            self.send_json(400, {"status": "error", "message": "count must be between 1 and 50"})
            return
        dares = [make_dare(category.lower() if category else None) for _ in range(count)]
        if count == 1:
            self.send_json(200, {"status": "success", **dares[0]})
        else:
            self.send_json(200, {"status": "success", "count": len(dares), "dares": dares})
