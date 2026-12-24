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
        "locked": False
    },
    "vault": {
        "description": "The core vault. The escape terminal glows ahead",
        "exits": ["lobby"],
        "files": {},
        "locked": True,
        "pin": "1947"
    },
}

cmdlist = {
     "scan":{
        "usage": "\n Usage: Scan the nodes available"
        },
     "ls":{
            "usage": "\n Usage: List the available files in the node"
        },
     "cat":{
            "usage": "\n Usage: Read a file",
            "use": "How To Use: cat <file>"
        },
     "unlock":{
            "usage": "\n Usage: Unlock the node",
            "use": "How To Use: unlock <room> <pin>"
        },
     "cd":{
            "usage": "\n Usage: Navigate through nodes",
            "use": "How to Use: cd <room> "
        },
     "quit":{
            "usage": "\n Usage: Quit the game",
        }
    }

room = "lobby"
trace = 0

print("\n" + "=" * 40)
print(" SIGNAL BREAK // NODE: LOBBY")
print("=" * 40)
print("You Are in a Dark lobby")
print("Cmd list: scan, ls, cat <file>, unlock <room> <pin>, cd <room>, quit, help")

while True:
    raw = input(f"\n[{room} | TRACE {min(trace, 100)}%] > ").lower().strip()
    words = raw.split()
    if len(words) == 0:
        continue

    cmd = words[0]
    if cmd == "quit":
        print("\n [!] connection interrupted by user")
        break

    elif cmd == "scan":
        print("\n connected nodes:")
        for ex in rooms[room]["exits"]:
            state = "LOCKED" if rooms[ex]["locked"] else "OPEN"
            print(f"   -> {ex:<12} [{state}]")

    elif cmd == "ls":
        files = rooms[room]["files"]
        if len(files) == 0:
            print(" [i] no files in this node")
        else:
            print("\n files found:")
            for name in files:
                print(f"   - {name}")

    elif cmd == "cat":
        if len(words) < 2:
            print(" [?] cat which file?")
            continue
        filename = words[1]
        if filename in rooms[room]["files"]:
            print(f"\n --- {filename} ---")
            print(" ", rooms[room]["files"][filename])
            print(" " + "-" * (len(filename) + 8))
        else:
            print(f" [x] file '{filename}' not found here")

    elif cmd == "unlock":
        if len(words) < 3:
            print("usage: unlock <room> <pin>")
            continue
        target = words[1]
        code = words[2]
        if target not in rooms[room]["exits"]:
            print(" [!] can't reach that node from here")
        elif not rooms[target]["locked"]:
            print(f" [x] access not needed: {target} is already unlocked")
        elif code == rooms[target]["pin"]:
            rooms[target]["locked"] = False
            print(f" [+] access granted: {target} unlocked")
        else:
            bump = random.randint(20, 30)
            trace += bump
            print(f" [x] wrong pin. trace +{bump}% ({min(trace, 100)}%)")
            if trace >= 100:
                print("\n [!] TRACE COMPLETED. CONNECTION TERMINATED WITH EXIT CODE 0")
                break

    elif cmd == "cd":
        if len(words) < 2:
            print(" [?] cd to where?")
            continue
        dest = words[1]
        if dest not in rooms[room]["exits"]:
            print(" [!] Invalid destination")
        elif rooms[dest]["locked"]:
            print(f" [x] access denied: {dest} is locked")
        else:
            room = dest
            print(f"\n [{room.upper()}]")
            print(" ", rooms[room]["description"])
            if room == "vault":
                print("\n [+] SIGNAL BREACHED. YOU WIN.")
                break
    elif cmd == "help":
        if len(words) < 2:
            print(" [?] help for what?")
            continue
        help = words[1]
        if help == "scan":
            print(cmdlist["scan"]["usage"])
        elif help == "ls":
            print(cmdlist["ls"]["usage"])
        elif help == "cat":0
            print(cmdlist["cat"]["usage"])
            print(cmdlist["cat"]["use"])
        elif help == "unlock":
            print(cmdlist["unlock"]["usage"])
            print(cmdlist["unlock"]["use"])
        elif help == "cd":
            print(cmdlist["cd"]["usage"])
            print(cmdlist["cd"]["use"])
        elif help == "quit":
            print(cmdlist["quit"]["usage"])
        else:
            print("\n [!] unknown command")
    else:
        print(" [?] unknown command. try: scan, ls, cat <file>, unlock <room> <pin>, cd <room>, quit, help")