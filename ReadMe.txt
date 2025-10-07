# ChatRec Offline Reply Recommendation System

### Run Demo
1. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```
2. Train demo model:
   ```bash
   python train_demo.py
   ```
3. Generate reply:
   ```bash
   python -m src.chatrec generate --history history.txt --model_dir artifacts/model
   ```

Check sample_datasets for sample chat CSVs.
