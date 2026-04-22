"""
Kronos inference wrapper.
Emits JSON: {"direction": "UP"|"DOWN", "confidence": float}

Usage:
  python scripts/kronos_infer.py --asset BTC --data examples/prediction_history.jsonl

Requirements:
  - Run scripts/setup_kronos.sh to clone/install Kronos.
  - Ensure any required model weights are available per Kronos docs.
"""
from __future__ import annotations
import argparse, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KRONOS_DIR = ROOT / '.kronos'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--asset', required=True)
    ap.add_argument('--data', required=False, default='')
    args = ap.parse_args()

    if not KRONOS_DIR.exists():
        print(json.dumps({
            'error': 'Kronos repo not installed. Run scripts/setup_kronos.sh first.'
        }))
        sys.exit(2)

    # TODO: Implement actual Kronos model loading and inference call here.
    # Leaving as an explicit stub to avoid misleading outputs.
    print(json.dumps({
        'error': 'Kronos inference not wired in this CPU environment. After setup on a GPU-enabled env, add the call to Kronos here.'
    }))
    sys.exit(2)

if __name__ == '__main__':
    main()
