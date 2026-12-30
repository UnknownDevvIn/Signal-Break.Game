levels = {
    "l1": {
        "lobby": {
            "dis": "Old relay lobby, mostly dark except for a couple of green monitor lights. Three hallways go off into the back, and there's a locked steel vault straight ahead.",
            "unl": True,
            "exits": ["reception"],
            "file": {
                "log01.txt": """LOG 01 // NOV 15 2002 - 3:42 AM // K
                been two years since AEGIS killed the open web. used y2k as an excuse to push directive 7 and lock everyone inside the grid. now they own every cable and charge for every byte.

                this relay was suppposed to be wiped in 2000 but whoever did the job rushed it. the vault is still alive. pretty sure its one of the last unlogged backdoor left in sector 1.

                 gonna leave notes like this at every node i enter just in case something goes sideways. check reception first, the old badge terminal there should help with the power_grid door."""
            }
        },
        "reception": {
            "dis": "Beat-up front desk under a buzzing light. Loose sign-in sheets all over the floor, and a badge terminal still blinking in the corner.",
            "unl": True,
            "exits": ["lobby", "logs_room", "power_grid", "vault"],
            "file": {
                "badge_notes.txt": """INTERNAL STICKY // FRONT DESK

                guys stop writing the power_grid code on the desk!!

                after a power reset it defaults back to the year unix time started. if you forgot when Epoch Time started look it up,
                seriously stop leaving it on post-its.""",
                "visitor.log": """VISITOR LOG // NOV 12 2000 - 21:14

                AEGIS sweep team signed out 9:14PM
                note: split vault lock across 2 terminals before lockdown. full wipe still pending (didnt have time tonight, come back monday)"""
            }
        },
        "logs_room": {
            "dis": "Back room with old tape reels still clicking. One CRT monitor in the corner keeps looping half-corrupted logs.",
            "unl": True,
            "exits": ["reception"],
            "file": {
                "relay4.txt": """RELAY DUMP // LOG 04

                aes-00 header corrupted, spitting out raw 8-bit ascii instead.
                first half of the vault pin is right here:

                00111000  00110111"""
            }
        },
        "power_grid": {
            "dis": "Breaker room. Bare copper lines and loud fuse boxes along the wall. Looks pretty sketch, honestly.",
            "unl": False,
            "pass": "1970",
            "exits": ["reception", "maintenance"],
            "file": {
                "breaker.txt": """BREAKER STATUS // NODE 01

                main grid powered back up. reserve batteries kicked over to the maintenanve terminal in the back, sitting at 18%.

                check the service terminal in maintenance before the battery dies."""
            }
        },
        "maintenance": {
            "dis": "Small back room stuffed with coiled cables and dead hardware. Dusty terminal behind a cooling rack still has power.",
            "unl": True,
            "exits": ["power_grid"],
            "file": {
                "backuprecord.txt": """SERVICE TERMINAL // BACKUP RECORD

                last 2 digits of the vault pin are in hex (base-16):

                0x2F

                sanity check: convert 0x2F to decimal (2 * 16 + 15)."""
            }
        },
        "vault": {
            "dis": """[LEVEL 1 CLEARED // xxx COINS]

            you're in routing through node 01....

            wait there's another uplogged router still pinging in sector 1 heading there now. -K""",
            "unl": False,
            "pass": "8747",
            "exits": ["reception"]
        }
    },
    "l2": {
        "node_entry": {
            "dis": "Cramped wiring closet, pretty warm in here. Patch cables run out of a blinking router box toward three doors: proxy, cache, and a heavier firewall door bolted shut.",
            "unl": True,
            "exits": ["proxy_room", "cache_bay", "firewall", "core_router"],
            "file": {
                "log02.txt": """LOG 02 // NOV 16, 2002 - 1:17 AM // K

                made it out of the relay station without tripping a sweep. this unlogged router is way older than the maps say - its still pushing ghost traffic around sector 1."""
            }
        },
        "proxy_room": {
            "dis": "Low ceiling, a few quiet rack units. One amber LED blinking on the wall next to a clipboard covered in coffee rings.",
            "unl": True,
            "exits": ["node_entry"],
            "file": {
                "http_notes.txt": """OPS MEMO // PROXY GATE

                stop resetting the firewall hatch pin! firewall hatch pin matches the default alt-HTTP proxy port (4 digits). stop writing it on the rack door."""
            }
        },
        "cache_bay": {
            "dis": "Cold narrow aisle full of old backup drives. Service panel is hanging half open, tiny LCD screen flashing static.",
            "unl": True,
            "exits": ["node_entry"],
            "file": {
                "cache_dump.txt": """CACHE DUMP // SEGMENT A

                first 2 digits of the core router pin were encoded in Base 64:

                NjQ=

                (standard base 64 -> text. two digits only.)"""
            }
        },
        "firewall": {
            "dis": "Quiet airlock with red strip lights overhead. Keypad next to the heavy door leading deeper into the racks.",
            "unl": False,
            "pass": "8080",
            "exits": ["node_entry", "server_rack"],
            "file": {
                "gate_log.txt": """FIREWALL AUDIT // SECTOR 1

                outbound rules byppassed. inner bulkhead unlatched.
                traffic flowing cleanly to server_rack -head in there and grab the second half of the core key before the automated sweep wakes up."""
            }
        },
        "server_rack": {
            "dis": "Rows of tall black server cages. The fans are loud as hell in here. One console screen near the back is unlocked.",
            "unl": True,
            "exits": ["firewall"],
            "file": {
                "console.txt": """CONSOLE NOTE // RACK 04

                last 2 digits of the core_router pin are written in normal english, just shifted 13 letters:

                gjragl

                (shift each letter 13 places in the english alphabet.)"""
            }
        },
        "core_router": {
            "dis": """[LEVEL 2 CLEARED // xxx COINS]

            backbone access granted. routing through sector 1 core...

            wait. the routing table isnt empty. there's a live heartbeat coming from an old broadcast tower on the edge of the grid. Someone else is still online. -K""",
            "unl": False,
            "pass": "6420",
            "exits": ["node_entry"]
        }
    },
    "l3": {
        "tower_base": {
            "dis": "Concrete floor, rusted chain-link fence around the perimeter. The radio mastt goes straight up past the roof. Lift door is straight ahead, two side rooms are unlocked.",
            "unl": True,
            "exits": ["switchboard", "tape_deck", "lift_door", "roof_dish"],
            "file": {
                "log03.txt": """LOG 03 // NOV 17, 2002 - 2:08 AM // K

                found the heartbeat source. an old pre directive broadcast tower sitting outside the sector 1 fence line. someone rigged the roof_dish to bypass the grid completely.

                the freight lift is locked down. check switch board to get it moving, then check tape_deck for the first half of the dish key."""
            }
        },
        "switchboard": {
            "dis": "Old copper patch panels with half-peeled tape labels. Someone left a handset off the hook, just static coming through.",
            "unl": True,
            "exits": ["tower_base"],
            "file": {
                "patch_note.txt": """MAINTENANCE // LIFT OVERRIDE

                stopped using the old analog code after the rain short-circuited panel 2.
                lift_door now matches the default secure HTTPS port."""
            }
        },
        "tape_deck": {
            "dis": "Shelves packed with old reel-to-reel tapes. One tape is already loaded on the desk player, halfway through the spool.",
            "unl": True,
            "exits": ["tower_base"],
            "file": {
                "reel_007.txt": """BROADCAST REEL #007 // HEADER

                first 2 digits of the roof_dish pin are stored in octal (base-8):

                 0o37"""
            }
        },
        "lift_door": {
            "dis": "Beat-up steel frieght elevator. Numeric keypad mounted next to the call button, green LED blinking.",
            "unl": False,
            "pass": "443",
            "exits": ["tower_base", "control_room"],
            "file": {
                "lift_log.txt": """LIFT STATUS // FLOOR 04

                cab cleared for ascent to control_room.
                 warning: high wind on upper deck. check the transmitter console inside for the second half of the roof_dish code."""
            }
        },
        "control_room": {
            "dis": "Small glass booth above the tower. You can see most of Sector 1 from the window. One CRT terminal is still running next to a radio desk.",
            "unl": True,
            "exits": ["lift_door"],
            "file": {
                "beacon.txt": """OPERATOR NOTE // BEACON DESK

                last 2 digits of the roof_dish pin are repeating on the emergency beacon in Morse code:

                ----. ----."""
            }
        },
        "roof_dish": {
            "dis": """[LEVEL 3 CLEARED // xxx COINS]

            dish aligned. encrypted handshake locked...

            a reply just popped up on screen from an unknown handle:
            "thought i was the the only one left digging through sector 1. meet me at the old subway hub. -M" """,
            "unl": False,
            "pass": "3199",
            "exits": ["tower_base"]
        }
    },
    "l4": {
        "platform_b": {
            "dis": "Empty platform, tracks are rusted. Ticket booth and signal box are open on the left, metal service gate is shut at the end of the platform.",
            "unl": True,
            "exits": ["ticket_booth", "signal_box", "service_gate", "tunnel_hub"],
            "file": {
                "log04.txt": """LOG 04 // NOV 18, 2002 - 12:40 AM // K

                made it to the old subway hub M mentioned. Place has been shut down since before directive 7.

                no sign of M yet, just a powered-up junction door at the end of the tunnel. check ticket_booth for the service_gate code, and signal_box for the first half of the tunnel_hub pin."""
            }
        },
        "ticket_booth": {
            "dis": "Small glass booth with cracked windows. Old fare sheets taped to the wall and one dead CRT monitor.",
            "unl": True,
            "exits": ["platform_b"],
            "file": {
                "ops_memo.txt": """SUBWAY OPS // GATE ACCESS

                switched the service gate lock off the old keycard system.
                new pin matches the default SSH port (2 digits) 

                should be muscle memory if youve ever logged into a remote linux box."""
            }
        },
        "signal_box": {
            "dis": "Tight metal closet packed with rail switches and wires. Small notepad sitting on top of the breaker box.",
            "unl": True,
            "exits": ["platform_b"],
            "file": {
                "track_a.txt": """SIGNAL LOG // LINE A

                first 2 digits of the tunnel_hub pin written in Roman numerals:

                LVIII"""
            }
        },
        "service_gate": {
            "dis": "Heavy steel gate blocking the stairs down the track. Standard numeric keypad bolted to the frame.",
            "unl": False,
            "pass": "22",
            "exits": ["platform_b", "relay_pit"],
            "file": {
                "gate_note.txt": """GATE OVERRIDE // LOWER LEVEL

                access cleared for relay_pit.
                M left the second half of the tunnel hub pin down there on the spare terminal. move quick."""
            }
        },
        "relay_pit": {
            "dis": "Concrete tunnel underneath the platform. Damp floor, thick power cables along the wall, one laptop left open.",
            "unl": True,
            "exits": ["service_gate"],
            "file": {
                "from_m.txt": """NOTE // -M

                couldnt wait around, sweep drone passed overhead twice.
                last 2 digits of the tunnel_hub pin are shifted forward by 3 letters in the alphabet (Caesar +3):

                IRXUWHHQ"""
            }
        },
        "tunnel_hub": {
            "dis": """[LEVEL 4 CLEARED // xxx COINS]

            [NEW TOOL UNLOCKED: ls -a]

            door unlocked. empty chair, half-finished cup of coffee, desk terminal still on.

            one line left on screen:
            "you're slow, K. next node is under the main server vault. bring a flashlight. - M\"""",
            "unl": False,
            "pass": "5814",
            "exits": ["platform_b"]
        }
    },
    "l5": {
        "drain_entry": {
            "dis": "Drainage tunnel under the main server vault. Wet floor, two side doors open, heavy airlock at the end.",
            "unl": True,
            "exits": ["intake_pipe", "pump_room", "airlock", "vault_core"],
            "file": {
                "log05.txt": """LOG 05 // NOV 18, 2002 - 2:15 AM // K

                made it under the vault. M wasn't kidding about bringing a flashlight, half the strip lights down here are blown out.

                looks like M started hiding the real notes as dotfiles so automated sweeps dont wipe them. if a room looks empty or useless at first, run ls -a to see what's actually sitting in there. check intake_pipe first for the airlock code."""
            }
        },
        "intake_pipe": {
            "dis": "Narrow concrete alcove with thick steel pipes overhead. One old panel screwed shut on the wall.",
            "unl": True,
            "exits": ["drain_entry"],
            "file": {
                "readme.txt": """INTAKE SCHEDULE // 1999

                routine flush cycles: tuesday / friday at 3:00.
                pressure valve 4 replaced oct 99.
                nothing else logged on this terminal."""
            },
            "hfile": {
                ".env": """AIRLOCK NOTE // INTAKE

                had to drop the real code in here since sweeps keep checking readme.txt.

                the airlock keypad matches the default DNS port. shouldnt need to write this down twice."""
            }
        },
        "pump_room": {
            "dis": "Loud room with two water pumps, only one still running. Rusty toolbox left open on a crate.",
            "unl": True,
            "exits": ["drain_entry"],
            "file": {
                "status.log": """PUMP STATUS // DRAINAGE

                pump 1: online (running at 60%)
                pump 2: dead since feb 2000 (burnt motor)
                no further notes."""
            },
            "hfile": {
                ".pin_a.bak": """BACKUP NOTE // VAULT CORE A

                first 2 digits of the vault_core pin are stored in binary:

                101010

                (convert base-2 to decimal. 2 digits.)"""
            }
        },
        "airlock": {
            "dis": "Heavy steel airlock with a rusted keypad on the frame. Leads straight into coolant_bay.",
            "unl": False,
            "pass": "53",
            "exits": ["drain_entry", "coolant_bay"],
            "file": {
                "override.txt": """AIRLOCK OVERRIDE // LOWER LEVEL

                airlock unlatched. coolant_bay is open right behind this door.

                M moved the second half of the vault_core pin in there before heading deeper. grab it before the pressure alarm resets."""
            }
        },
        "coolant_bay": {
            "dis": "Cold room lined with blue insulated pipes and chiller units. Old laptop sitting on the floor.",
            "unl": True,
            "exits": ["airlock"],
            "file": {
                "from_m2.txt": """NOTE // -M

                still ahead of you, K. sweep team almost caught me checking the upper shaft so i couldnt wait around.

                last 2 digits of the vault_core pin are written as ASCII decimal codes:

                55 49

                (look up each number on an ascii table to get the 2 digits.)"""
            }
        },
        "vault_core": {
            "dis": """[LEVEL 5 CLEARED // xxx COINS]

            cold storage server racks running completely offline. one terminal lit up near the front:

            "good, you figured out ls -a. the ledger backup is right behind this wall, but we still have to get past the inner ring. keep moving. - M" """,
            "unl": False,
            "pass": "4271",
            "exits": ["drain_entry"]
        }
    }
}