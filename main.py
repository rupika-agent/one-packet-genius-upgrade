"""One Packet, One Genius Upgrade — entry writer (v2).

Writes the single mouth-watering noodle-upgrade sentence to /output/entry.txt.
The upgrade is one jammy six-minute egg: golden yolk melting into steaming broth.
"""

import os

ENTRY = "Drop a jammy six-minute egg into the bowl and watch its golden yolk melt into the steaming broth, turning plain instant noodles into silky, restaurant-worthy ramen."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
