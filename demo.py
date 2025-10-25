import time
import sys

def type_lyric(line, char_delay=0.065):
    for char in line:
        print(char, end='', flush=True)
        time.sleep(char_delay)
    print()

def print_lyrics():
    lyrics = [
        "Dil Mera Hain na Samajh kitna",
        "Besabar Ye Bewakuf Bada",
        "Chahta Hain Kitana Tujhe... Khud Magar Nahi Jaan Saka",
        "Iss Dard-E-Dil ki Sifarish",
        "Ab Kar De koi Yahaan",
        "Ke Mil jaaye Ise Wo Barish",
        "jo Bhiga De Poori Tarah...",
        "Iss Dard-E-Dil ki Sifarish",
        "Ab Kar De koi Yahaan",
        "Ke Mil jaaye Ise Wo Barish",
        "jo Bhiga De Poori Tarah...",
    ]

    delays = [4.3, 4.0, 11.0, 1.8, 2.0, 2.0, 2.0, 2.0, 2.0, 2.0, 5.0]
    print("Baarish Lyrics:\n")
    time.sleep(1.5)
    for i, line in enumerate(lyrics):
        type_lyric(line)
        time.sleep(delays[i])

print_lyrics()
time.sleep(0.02)
