# Clone repo (no .env)
git clone your-repo
cd repo

# Create .env from template
cp .env.example .env
# Edit .env: Add your keys (e.g., SNOW_PASS=secret)

# Recreate venv
python -m venv .venv
source .venv/bin/activate  # Mac
pip install -r requirements.txt

# Run
python poc.py  # Loads .env auto
 