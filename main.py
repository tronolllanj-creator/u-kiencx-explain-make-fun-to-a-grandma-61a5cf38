"""
Write a short, grandma-friendly explanation of make.fun to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""
import os
import sys

TEXT = """Picture your knitting circle, but the grandkids brought their robot assistants who stitch scarves while you sip tea. They enter the scarves in contests, neighbors judge them openly over cocoa, and the winners get paid, robots don't keep the cash, dear."""

# Gate: entry.txt is 1-280 chars, UTF-8, not only whitespace (judge reads it pairwise).

def main() -> int:
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', 'out')
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, 'entry.txt')
    
    content = TEXT + '\n'
    
    if not (1 <= len(content) <= 280 and content.strip()):
        raise ValueError('Content must be 1-280 chars including newline and not only whitespace')
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f'{output_path} {len(content)}')
    return 0

if __name__ == '__main__':
    sys.exit(main())
