ALARM_WORDS = [
    "catastrophe", "effondrement", "crise", "alerte", "panique", "drame", 
    "scandale", "désastre", "chaos", "urgence"
]

def detect_alarmism(text):
    count = sum(1 for word in ALARM_WORDS if word.lower() in text.lower())
    return count >= 2
