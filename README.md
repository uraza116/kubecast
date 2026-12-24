# kubecast

Forecast a server's CPU and request load a few minutes ahead, and run the model the way production ML teams do: tracked experiments, a model registry, an API, monitoring, drift detection and automated retraining.

> **Status:** early development. Sections are added as each part is built.

## Data

Synthetic data only: a demo app under a generated load pattern, scraped by Prometheus and exported with [promdump](https://github.com/uraza116/promdump). Datasets are kept outside the repo.

## Run from source

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
ruff check .
pytest
```

## License

MIT, see [LICENSE](LICENSE).
