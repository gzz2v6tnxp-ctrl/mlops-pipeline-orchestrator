"""Deployment job.

Promotes the trained model to the "current" model used by the serving API.
"""

import os
import shutil

ARTIFACT_DIR = "/artifacts"
SOURCE_MODEL = os.path.join(ARTIFACT_DIR, "models", "model.pkl")
TARGET_MODEL = os.path.join(ARTIFACT_DIR, "current_model.pkl")

def deploy():
    if not os.path.exists(SOURCE_MODEL):
        raise FileNotFoundError(f"Source model not found at {SOURCE_MODEL}")
    
    print(f"Deploying {SOURCE_MODEL} to {TARGET_MODEL}...")
    shutil.copy2(SOURCE_MODEL, TARGET_MODEL)
    print("Deployment complete.")

if __name__ == "__main__":
    deploy()
