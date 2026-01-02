#!/usr/bin/env python3
"""
Constellation Visualizer
A beautiful ASCII art generator for constellations with their mythology
"""

import random
import time
import sys


class Constellation:
    def __init__(self, name, stars, connections, story):
        self.name = name
        self.stars = stars  # List of (x, y) coordinates
        self.connections = connections  # List of (star1_idx, star2_idx)
        self.story = story


CONSTELLATIONS = [
    Constellation(
        name="Orion",
        stars=[(15, 5), (18, 5), (12, 8), (16, 8), (20, 8), (16, 12), (14, 15)],
        connections=[(0, 1), (2, 3), (3, 4), (2, 5), (4, 5), (5, 6)],
        story="The great hunter of Greek mythology, placed among the stars by Zeus."
    ),
    Constellation(
        name="Big Dipper",
        stars=[(5, 5), (8, 6), (12, 6), (15, 7), (16, 10), (13, 12), (10, 11)],
        connections=[(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6)],
        story="Part of Ursa Major, this asterism has guided travelers for millennia."
    ),
    Constellation(
        name="Cassiopeia",
        stars=[(10, 8), (13, 6), (16, 5), (19, 6), (22, 8)],
        connections=[(0, 1), (1, 2), (2, 3), (3, 4)],
        story="The vain queen who boasted of her beauty, eternally circling the pole."
    ),
    Constellation(
        name="Leo",
        stars=[(8, 10), (12, 8), (16, 7), (18, 9), (16, 11), (12, 12)],
        connections=[(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0)],
        story="The Nemean Lion slain by Hercules, immortalized in the stars."
    ),
]


def create_night_sky(width=60, height=20, num_bg_stars=50):
    """Create a canvas with background stars"""
    sky = [[' ' for _ in range(width)] for _ in range(height)]

    # Add random background stars
    for _ in range(num_bg_stars):
        x = random.randint(0, width - 1)
        y = random.randint(0, height - 1)
        sky[y][x] = '.'

    return sky


def draw_constellation(sky, constellation):
    """Draw constellation on the sky canvas"""
    # Draw connections
    for start_idx, end_idx in constellation.connections:
        x1, y1 = constellation.stars[start_idx]
        x2, y2 = constellation.stars[end_idx]
        draw_line(sky, x1, y1, x2, y2)

    # Draw stars (overwrite connections)
    for x, y in constellation.stars:
        if 0 <= y < len(sky) and 0 <= x < len(sky[0]):
            sky[y][x] = '★'


def draw_line(sky, x1, y1, x2, y2):
    """Draw a line between two points using Bresenham's algorithm"""
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)
    sx = 1 if x1 < x2 else -1
    sy = 1 if y1 < y2 else -1
    err = dx - dy

    while True:
        if 0 <= y1 < len(sky) and 0 <= x1 < len(sky[0]):
            if sky[y1][x1] == ' ' or sky[y1][x1] == '.':
                sky[y1][x1] = '─' if dx > dy else '│'

        if x1 == x2 and y1 == y2:
            break

        e2 = 2 * err
        if e2 > -dy:
            err -= dy
            x1 += sx
        if e2 < dx:
            err += dx
            y1 += sy


def print_sky(sky):
    """Print the night sky"""
    border = "═" * (len(sky[0]) + 2)
    print(f"╔{border}╗")
    for row in sky:
        print(f"║ {''.join(row)} ║")
    print(f"╚{border}╝")


def animate_text(text, delay=0.03):
    """Animate text printing"""
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()


def main():
    """Main program"""
    print("\n" + "✨" * 30)
    animate_text("      🌟 CONSTELLATION VISUALIZER 🌟", delay=0.05)
    print("✨" * 30 + "\n")

    while True:
        print("\nChoose a constellation to view:")
        for i, const in enumerate(CONSTELLATIONS, 1):
            print(f"  {i}. {const.name}")
        print(f"  {len(CONSTELLATIONS) + 1}. Random")
        print(f"  {len(CONSTELLATIONS) + 2}. Exit")

        try:
            choice = input("\nYour choice: ").strip()

            if choice == str(len(CONSTELLATIONS) + 2):
                animate_text("\n✨ May the stars guide your way! ✨\n")
                break

            if choice == str(len(CONSTELLATIONS) + 1):
                constellation = random.choice(CONSTELLATIONS)
            else:
                idx = int(choice) - 1
                if 0 <= idx < len(CONSTELLATIONS):
                    constellation = CONSTELLATIONS[idx]
                else:
                    print("Invalid choice. Please try again.")
                    continue

            # Create and display the constellation
            print("\n" + "─" * 60)
            animate_text(f"\n✦ {constellation.name.upper()} ✦\n", delay=0.08)

            sky = create_night_sky()
            draw_constellation(sky, constellation)
            print()
            print_sky(sky)

            print(f"\n📖 Story: {constellation.story}\n")
            print("─" * 60)

            input("\nPress Enter to continue...")

        except (ValueError, KeyboardInterrupt):
            print("\n\n✨ May the stars guide your way! ✨\n")
            break


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n✨ May the stars guide your way! ✨\n")
