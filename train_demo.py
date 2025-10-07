import yaml, joblib, json
from src.train_eval import train_offline

cfg = yaml.safe_load(open("config.yaml","r"))
out = train_offline(cfg)
meta = {"model_dir": out.model_dir, "metrics": out.metrics}
joblib.dump(meta, cfg["general"]["joblib_path"])
print("Training done. Metrics:", json.dumps(out.metrics, indent=2))
