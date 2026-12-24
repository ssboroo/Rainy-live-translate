import argparse
import time
import json
from talivesub.mongolian_ct2 import MongolianCT2Translator

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("model")
    args = parser.parse_args()
    started = time.perf_counter()
    engine = MongolianCT2Translator(args.model)
    load_ms = (time.perf_counter() - started) * 1000
    samples = ["Hello, how are you?", "Please close the door.", "The train arrives at nine.", "We need to finish this project today.", "Your payment was successful."]
    rows = []
    for sample in samples:
        started = time.perf_counter()
        output = engine.translate(sample, "en")
        rows.append({"source": sample, "translation": output, "latency_ms": round((time.perf_counter()-started)*1000, 2)})
    print(json.dumps({"load_ms": round(load_ms,2), "samples": rows}, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
