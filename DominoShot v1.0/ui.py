import re

class Colors:
    RESET   = "\033[0m"
    BOLD    = "\033[1m"
    DIM     = "\033[2m"
    
    # Text Colors
    RED     = "\033[91m"  # Headers 
    GREEN   = "\033[92m"  # Money
    YELLOW  = "\033[93m"  # Bluffs / Coins / Prompts
    BLUE    = "\033[94m"  # Info / Turns
    PURPLE  = "\033[95m"  # Cards
    CYAN    = "\033[96m"  # System / Headers
    GRAY    = "\033[90m"  # Busts

def header(text):
    return f"{Colors.BOLD}{Colors.RED}{text}{Colors.RESET}"
        
def money_string(amount):
    return f"{Colors.GREEN}💰 {amount}{Colors.RESET}"

def visual_len(text):
    # 1. Strip ANSI color escape codes (they take 0 visual space)
    plain = re.sub(r'\x1b\[[0-9;]*m', '', text)
    
    # 2. Count double-width symbols/emojis (each adds +1 visual column)
    # Emojis generally live above unicode ordinal 0x2300
    emoji_extra = sum(1 for char in plain if ord(char) > 0x2300)
    
    return len(plain) + emoji_extra

def format_row(content, inner_width=60):
    vis_width = visual_len(content)
    padding = max(0, inner_width - vis_width)
    return f"║ {content}{' ' * padding}"

def title_screen(title):
    print("====================================")
    print(f"\t{title}")
    print("====================================")