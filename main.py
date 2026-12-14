"""havip: compact http utility for redirect hop (python)"""
import sys

def run(args: list[str]) -> int:
    print("havip: redirect-hop ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
