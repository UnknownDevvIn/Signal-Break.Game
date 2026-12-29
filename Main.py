levels = {
    "l1":{
        "lobby":{
            "des": "Abandoned relay hub bathed in dead green monitor light. Dust hangs in the air, three corridors branch off into the dark, and a sealed steel vault sits at the back.",
            "unl": True,
            "exits": ["reception"],
            "file":{
                "record2002.txt": """LOG 01 // NOV 15 2002 - 3:42 AM // K
                been two years since AEGIS killed the open web. used y2k as an excuse to push directive 7 and lock everyone inside the grid. now they own every cable and charge for every byte.
                
                this relay was suppposed to be wiped in 2000 but whoever did the job rushed it. the vault is still alive. pretty sure its one of the last unlogged backdoor left in sector 1.
                 
                 gonna leave notes like this at every node i enter just in case something goes sideways. check reception first, the old badge terminal there should help with the power_grid door."""
            }
        },
        "reception":{
            "des": "Cracked front desk under a buzzing bulb. Old sign-in sheets cover the floor, and a badge terminal is still blinking in the corner like it's waiting for someone.",
            "unl": True,
            "exits": ["lobby", "logs_room", "power_grid", "vault"],
            "file":{
                "badge_notes": """INTERNAL STICKY // FRONT DESK
                
                guys stop writing the power_grid code on the desk!!
                
                after a power reset it defaults back to the year unix time started. if you forgot when Epoch Time started look it up,
                seriously stop leaving it on post-its.""",
                "visitor.log": """VISITOR LOG // NOV 12 2000 - 21:14
                
                AEGIS sweep team signed out 9:14PM
                note: split vault lock across 2 terminals before lockdown. full wipe still pending (didnt have time tonight, come back monday)"""
            }
        },
        "logs_room":{
            "dis": "Tall tape reels clicking away in the dark. A burnt-in CRT in the corner keeps looping half-corrupted relay logs from decades ago.",
            "unl": True,
            "exits": ["reception"],
            "file":{
                "Relay4.txt": """aes-00 header corrupted, spitting out raw 8-bit ascii instead.
                first half of the vault pin is right here:
                
                00111000  00110111"""
            }
        },
        "power_grid":{
            "dis": "Bare copper cables and humming breaker boxes line the walls. The whole place feels like it's one bad surge away from going dark.",
            "unl": False,
            "pass": 1970,
            "exits": ["reception", "maintenance"],
            "file":{
                "breaker.txt": """BREAKER STATUS // NODE 01
                
                main grid powered back up. reserve batteries kicked over to the maintenanve terminal in the back, sitting at 18%.
                
                check the service terminal in maintenance before the battery dies."""
            }
        },
        "maintenance":{
            "dis": "Tight back room packed with coiled cables and dead hardware. A dusty service terminal sits wedged behind a cooling rack, screen still faintly glowing.",
            "unl": True,
            "exits": ["power_grid"],
            "file":{
                "backuprecord.txt": """SERVICE TERMINAL // BACKUP RECORD
                
                last 2 digits of the vault pin are in hex (base - 16):
                
                0x2F
                
                sanity check: same year grace hopper's team pulled that actual moth out of a relay and logged the first computer "bug"."""
            }
        },
        "vault":{
            "dis": """[LEVEL 1 CLEARED // xxx COINS]
            
            you're in routing through node 01....
            
            wait there's another uplogged router still pinging in sector 1 heading there now. -K""",
            "unl": False,
            "exits": ["reception"],
            "pass": 8747
        }
    },
    "l2":{
        "node_entry":{
            "dis": "A cramped wiring closet humming with warm air. Dozens of braided patch cables snake out of a blinking router box toward three steel hatches: one labeled proxy, one labeled cache, and a free heavier firewall door bolted shut.",
            "unl": True,
            "exits": ["proxy_room", "cache_bay", "firewall", "core_roter"],
            "file": {
                "node_entry.txt": """LOG 02 // NOV 16, 2002 - 1:17 AM // K
                
                made it out of the relay station without tripping a sweep. this unlogged router is way older than the maps say - its still pushing ghost traffic around sector 1."""
            }
        },
        "proxy_room":{
            "dis": "Low ceiling packed with silent rack units. A single amber diagnostic LED pulses steady against the wall, next to a clipboard covered in frantic coffe rings.",
            "unl": True,
            "exits": ["node_entry"],
            "file": {
                "http_notes.txt": """OPS MEMO // PROXY GATE
                
                stop resetting the firewall hatch pin! firewall hatch pin matches the default alt-HTTP proxy port (4 digits). stop writing it on the rack door."""
            }
        },
        "cache_bay":{
            "dis": "Cold, narrow aisle lined with spinning backup drives. A half-open service panel hangs off the wall, spitting faint static onto a tiny LCD Screen",
            "unl": True,
            "exits": ["node_entry"],
            "file": {
                "cache_dump.txt": """CACHE DUMP // SEGMENT A
                
                first 2 digits of the core router pin were encoded in Base 64:
                
                NjQ=
                
                (standard base 64 -> text. two digits only.)"""
            }
        },
        "firewall":{
            "dis": "A dead-quiet airlock bathed in red strip lighting. One heavy keypad controls the bulkhead leading deeper into the routing rack.",
            "unl": False,
            "pass": 8080,
            "exits": ["node_entry", "server_rack"],
            "file":{
                "gate_log.txt": """FIREWALL AUDIT // SECTOR 1
                
                outbound rules byppassed. inner bulkhead unlatched.
                traffic flowing cleanly to server_rack -head in there and grab the second half of the core key before the automated sweep wakes up."""
            }
        },
        "server_rack":{
            "dis": "Towering black cages packed wall to wall with blades. The fans roar loud enough to drown out your footsteps, and one console screen sits unlocked with a blinking cursor. ",
            "unl": True,
            "exits": ["firewall"],
            "file": {
                "console.txt": """ CONSOLE NOTE // RACK 04
                
                last 2 digits of the core_router pin are written in normal english, just shifted 13 letters:
                
                gjragl
                
                (shift each letter 13 places in the english alphabet.)"""
            }
        },
        "core_router":{
            "dis": """[LEVEL 2 CLEARED // xxx COINS]
            
            backbone access granted. routing through sector 1 core...
            
            wait. the routing table isnt empty. there's a live heartbeat coming from an old broadcast tower on the edge of the grid. Someone else is still online. -K""",
            "unl": False,
            "pass": 6420,
            "exits": ["node_entry"]
        }
    }
}

