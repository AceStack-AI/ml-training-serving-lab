"""Entry point for training or serving the fixed fixture."""
import json
import sys
from .dataset import fixture, rows
from .http import make_server
from .registry import Registry
from .serve import Scorer
from .train import train_and_evaluate


def main(argv):
    if argv == ["evaluate"]:
        print(json.dumps(train_and_evaluate(rows(), "2026-05-06"), indent=2))
    elif argv == ["serve"]:
        data = fixture("registry")
        server = make_server(Scorer(Registry(data["versions"], data["active"])), 4198)
        try:
            server.serve_forever()
        finally:
            server.server_close()
    else:
        raise SystemExit("Choose: evaluate or serve")


if __name__ == "__main__":
    main(sys.argv[1:])
