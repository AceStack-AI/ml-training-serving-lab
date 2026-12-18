# ML Training and Serving Lab

This lab trains a simple dispatch-delay classifier from synthetic features. It includes a time-ordered split, a notebook, inference schema checks, and a small versioned registry. The files require no credentials, model download, extra dependencies or customer data.

Requires Python 3.11+ and Git. To rerun the notebook, open `notebooks/dispatch_evaluation.ipynb` in any Jupyter-compatible editor with a Python kernel. The same experiment runs in the terminal without Jupyter.

```sh
python3 -m ml_lab.cli evaluate
python3 -m ml_lab.cli serve
python3 -m unittest tests.test_smoke tests.test_public
```

The serving demo listens on `127.0.0.1:4198`. `GET /health` returns the current model and feature schema. `POST /predict` expects JSON with a schema name and a features object. All data remains in the local process.

| Area | Files |
| --- | --- |
| Data contract | `ml_lab/dataset.py`, `ml_lab/schema.py`, `fixtures/` |
| Training | `ml_lab/split.py`, `preprocess.py`, `model.py`, `train.py`, `evaluate.py` |
| Serving | `ml_lab/registry.py`, `serve.py`, `monitor.py`, `http.py` |

Open the pinned scenario at [AceStack AI](https://acestack.ai/repository-interview). Work on the selected pipeline and retain the existing public interfaces. Explain one uncertainty in the synthetic evaluation.

## Challenge · Restore compatibility after a serving incident

The new active model expects a different feature schema. Requests for the prior schema are silently scored with the active model. Reject incompatible inputs. Restore the newest healthy earlier revision for the requested schema in the same lineage. Make a repeated rollback idempotent, preserve previous prediction evidence, and compare the frozen replay before and after rollback.
