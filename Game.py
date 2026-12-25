import random

rooms = {
    "lobby": {
        "description": "You Are in a Dark lobby",
        "exits": ["logs_room", "vault"],
        "files": {
            "readme.txt": "Welcome intruder. Check logs_room for intel. Vault is locked."
        },
        "locked": False,
    },
    "logs_room": {
        "description": "Old system logs are scrolling across the wall",
        "exits": ["lobby"],
        "files": {
            "clue.txt": "Vault PIN = the year the first computer bug (a real moth) was logged."
        },
        "locked": False,
    },
    "vault": {
        "description": "The core vault. The escape terminal glows ahead",
        "exits": ["lobby"],
        "files": {},
        "locked": True,
        "pin": "1947",
    },
}

cmdlist = {
    "scan": {"usage": "Usage: Scan the nodes available"},
    "ls": {"usage": "Usage: List the available files in the node"},
    "cat": {"usage": "Usage: Read a file", "use": "How To Use: cat <file>"},
    "unlock": {"usage": "Usage: Unlock the node", "use": "How To Use: unlock <room> <pin>"},
    "cd": {"usage": "Usage: Navigate through nodes", "use": "How to Use: cd <room>"},
    "clear": {"usage": "Usage: Clear the terminal screen"},
    "quit": {"usage": "Usage: Quit the game"},
}

def new_state():
    return {
        "room": "lobby",
        "trace": 0,
        "unlocked": [],
        "done": False,
    }

def run_command(raw, state):
    words = raw.strip().lower().split()
    if len(words) == 0:
        return "", state

    cmd = words[0]
    room = state["room"]

    if cmd == "quit" or cmd == "reset":
        state["done"] = True
        return "[!] connection interrupted by user", state

    elif cmd == "clear":
        return "__CLEAR__", state

    elif cmd == "scan":
        reply = "connected nodes:"
        for ex in rooms[room]["exits"]:
            if rooms[ex]["locked"] and ex not in state["unlocked"]:
                label = "LOCKED"
            else:
                label = "OPEN"
            reply = reply + f"\n  -> {ex:<12} [{label}]"
        return reply, state

    elif cmd == "ls":
        files = rooms[room]["files"]
        if len(files) == 0:
            return "[i] no files in this node", state
        reply = "files found:"
        for name in files:
            reply = reply + f"\n  - {name}"
        return reply, state

    elif cmd == "cat":
        if len(words) < 2:
            return "[?] cat which file?", state
        filename = words[1]
        if filename in rooms[room]["files"]:
            content = rooms[room]["files"][filename]
            return f"--- {filename} ---\n{content}", state
        return f"[x] file '{filename}' not found here", state

    elif cmd == "unlock":
        if len(words) < 3:
            return "usage: unlock <room> <pin>", state
        target = words[1]
        code = words[2]

        if target not in rooms[room]["exits"]:
            return "[!] can't reach that node from here", state

        already_open = not rooms[target]["locked"] or target in state["unlocked"]
        if already_open:
            return f"[x] access not needed: {target} is already unlocked", state

        if code == rooms[target].get("pin"):
            state["unlocked"].append(target)
            return f"[+] access granted: {target} unlocked", state
        else:
            bump = random.randint(20, 30)
            state["trace"] += bump
            if state["trace"] >= 100:
                state["done"] = True
                return f"[x] wrong pin. trace +{bump}% (100%)\n[!] TRACE COMPLETED.", state
            return f"[x] wrong pin. trace +{bump}% ({state['trace']}%)", state

    elif cmd == "cd":
        if len(words) < 2:
            return "[?] cd to where?", state
        dest = words[1]

        if dest not in rooms[room]["exits"]:
            return "[!] invalid destination", state

        is_locked = rooms[dest]["locked"] and dest not in state["unlocked"]
        if is_locked:
            return f"[x] access denied: {dest} is locked", state

        state["room"] = dest
        reply = f"[{dest.upper()}]\n{rooms[dest]['description']}"
        if dest == "vault":
            state["done"] = True
            reply = reply + "\n[+] SIGNAL BREACHED. YOU WIN."
        return reply, state

    elif cmd == "help":
        if len(words) < 2:
            reply = "commands: "
            for name in cmdlist:
                reply = reply + name + ", "
            return reply + "(try: help <cmd>)", state
        topic = words[1]
        if topic in cmdlist:
            reply = cmdlist[topic]["usage"]
            if "use" in cmdlist[topic]:
                reply = reply + "\n" + cmdlist[topic]["use"]
            return reply, state
        return f"[!] unknown command: {topic}", state

    return "[?] unknown command. try: help", state

if __name__ == "__main__":
    state = new_state()
    print("SIGNAL BREAK // NODE: LOBBY")
    print("Cmd list: scan, ls, cat <file>, unlock <room> <pin>, cd <room>, clear, quit, help")
    while not state["done"]:
        raw = input(f"\n[{state['room']} | TRACE {min(state['trace'], 100)}%] > ")
        reply, state = run_command(raw, state)
        if reply == "__CLEAR__":
            print("\n" * 50)
        elif reply:
            print(reply)