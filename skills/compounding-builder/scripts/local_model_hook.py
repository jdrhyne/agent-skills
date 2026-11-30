#!/usr/bin/env python3
"""Probe or prompt one operator-selected, loopback OpenAI-compatible server."""

import argparse
import http.client
import json
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, required=True)
    sub = parser.add_subparsers(dest="mode", required=True)
    sub.add_parser("probe")
    run = sub.add_parser("run")
    run.add_argument("--model", required=True)
    args = parser.parse_args()
    if not 1 <= args.port <= 65535:
        parser.error("port must be between 1 and 65535")
    conn = http.client.HTTPConnection("127.0.0.1", args.port, timeout=30)
    try:
        if args.mode == "probe":
            conn.request("GET", "/v1/models")
        else:
            prompt = sys.stdin.read().strip()
            if not prompt or not args.model.strip():
                parser.error("run needs a model and a nonempty prompt on stdin")
            payload = {"model": args.model, "messages": [{"role": "user", "content": prompt}]}
            conn.request("POST", "/v1/chat/completions", json.dumps(payload),
                         {"Content-Type": "application/json"})
        response = conn.getresponse()
        if response.status != 200:
            raise ValueError("server returned HTTP {}".format(response.status))
        data = json.loads(response.read())
        if args.mode == "probe":
            if not isinstance(data["data"], list):
                raise ValueError("invalid model list")
            output = [row["id"] for row in data["data"]]
            if not output or not all(isinstance(item, str) and item.strip() for item in output):
                raise ValueError("server returned no usable model identifiers")
            print(json.dumps(output))
        else:
            output = data["choices"][0]["message"]["content"]
            if not isinstance(output, str) or not output.strip():
                raise ValueError("server returned an empty answer")
            print(output)
    except (ValueError, TypeError, KeyError, IndexError, OSError, http.client.HTTPException) as exc:
        print("Local inference failed: {}".format(exc), file=sys.stderr)
        return 1
    finally:
        conn.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
