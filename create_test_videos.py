import os
import json
from pathlib import Path

def generate_mappings():
    gifs_dir = Path("gifs")
    if not gifs_dir.exists() or not gifs_dir.is_dir():
        print("gifs directory not found.")
        return

    word_map = {}
    
    # Scan gifs directory
    for file in gifs_dir.iterdir():
        if file.is_file() and file.suffix.lower() == ".gif":
            # Get the exact filename for the path
            filename = file.name
            
            # Normalize the name to get the dictionary key
            # e.g., "Good_morning.gif" -> "good morning"
            # e.g., "Thank+you.gif" -> "thank you"
            # e.g., "What+is+your+Name.gif" -> "what is your name"
            name_without_ext = file.stem
            normalized_key = name_without_ext.lower().replace("+", " ").replace("_", " ").strip()
            
            # Add to word map
            relative_path = f"gifs/{filename}"
            word_map[normalized_key] = [relative_path]
            print(f"Mapped: '{normalized_key}' -> {relative_path}")

    # Write to word_videos.json and word_gifs.json
    with open("word_videos.json", "w", encoding="utf-8") as f:
        json.dump(word_map, f, indent=2)
    print("Successfully wrote word_videos.json")

    with open("word_gifs.json", "w", encoding="utf-8") as f:
        json.dump(word_map, f, indent=2)
    print("Successfully wrote word_gifs.json")

if __name__ == "__main__":
    generate_mappings()
