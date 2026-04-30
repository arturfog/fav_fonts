import sys
import os
from fontTools.ttLib import TTFont

def force_monospace(font_path):
    if not os.path.exists(font_path):
        print(f"Error: File '{font_path}' not found.")
        return

    print(f"Force-syncing glyph widths for {font_path}...")
    
    try:
        font = TTFont(font_path)
        
        # 1. Get the target width from a standard character (e.g., 'H' or 'n')
        # Glyph ID for space or 'H' is usually safe.
        target_width = font['hmtx']['space'][0]
        
        # 2. Force every glyph in the horizontal metrics table to this width
        for glyph_name in font['hmtx'].metrics:
            # metrics[glyph_name] is a list: [width, left_side_bearing]
            font['hmtx'].metrics[glyph_name] = (target_width, font['hmtx'].metrics[glyph_name][1])
        
        # 3. Set the metadata flags (from our previous attempt)
        font['post'].isFixedPitch = 1
        font['OS/2'].panose.bProportion = 9
        font['OS/2'].fsSelection |= (1 << 5)
        
        # 4. Save
        dir_name = os.path.dirname(font_path)
        out_file = os.path.join(dir_name, "StrictMono_" + os.path.basename(font_path))
        font.save(out_file)
        
        print(f"Successfully saved to: {out_file}")
        print(f"Target width used: {target_width}")
        
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python fix_mono.py <path_to_font_file>")
    else:
        force_monospace(sys.argv[1])
