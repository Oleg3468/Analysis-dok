#!/usr/bin/env python3
import os
import sys

def main():
    print("=" * 50)
    print("Analysis Dok - Algorithmic Trading Analyzer")
    print("=" * 50)
    print(f"Python: {sys.version}")
    print(f"Working directory: {os.getcwd()}")
    
    print("\nFiles in directory:")
    for f in sorted(os.listdir('.')):
        if os.path.isfile(f):
            size = os.path.getsize(f)
            print(f"  - {f} ({size} bytes)")
    print("=" * 50)

if __name__ == "__main__":
    main()
