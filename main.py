#!/usr/bin/env python3

import os
import sys

def main():
    # Get the output directory from environment variable
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    
    # Ensure the output directory exists
    os.makedirs(output_dir, exist_ok=True)
    
    # Write the gym excuse to entry.txt
    excuse = "Gym's closed for emergency squirrel removal again"
    output_path = os.path.join(output_dir, 'entry.txt')
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(excuse)
    
    return 0

if __name__ == '__main__':
    sys.exit(main())
