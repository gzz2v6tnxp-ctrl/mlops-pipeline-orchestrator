"""Airflow DAG for ML training pipeline.

This is a placeholder; the DAG will be implemented later with KubernetesPodOperator
for train, evaluate, and deploy steps.
"""

from __future__ import annotations

from datetime import datetime
from airflow import DAG
from airflow.providers.cncf.kubernetes.operators.pod import KubernetesPodOperator
from kubernetes.client import models as k8s

# Define the PVC volume mount for all jobs
volume_mount = k8s.V1VolumeMount(
    name="artifact-volume",
    mount_path="/artifacts",
    sub_path=None,
    read_only=False
)

volume = k8s.V1Volume(
    name="artifact-volume",
    persistent_volume_claim=k8s.V1PersistentVolumeClaimVolumeSource(
        claim_name="ml-artifacts-pvc"
    ),
)

# Common configuration for all pods
# Note: In a real setup, "in_cluster" should be True if Airflow is in K8s.
# Since Airflow is external (Docker Compose) but talking to K8s, we might need
# a connection or config_file. Ideally, we rely on the ~/.kube/config mounted.
default_pod_kwargs = {
    "namespace": "mlops",
    "image_pull_policy": "Always",
    "volumes": [volume],
    "volume_mounts": [volume_mount],
    "is_delete_operator_pod": True,  # Clean up pod after success
}

with DAG(
    dag_id="ml_training_pipeline",
    start_date=datetime(2024, 1, 1),
    schedule=None,  # Trigger manually
    catchup=False,
    tags=["mlops", "demo"],
) as dag:

    train_model = KubernetesPodOperator(
        task_id="train_model",
        name="mlops-train",
        image="gzz2v6tnxp/mlops-train:v1",
        cmds=["python", "train.py"],
        **default_pod_kwargs,
    )

    evaluate_model = KubernetesPodOperator(
        task_id="evaluate_model",
        name="mlops-evaluate",
        image="gzz2v6tnxp/mlops-evaluate:v1",
        cmds=["python", "evaluate.py"],
        **default_pod_kwargs,
    )

    deploy_model = KubernetesPodOperator(
        task_id="deploy_model",
        name="mlops-deploy",
        image="gzz2v6tnxp/mlops-deploy:v1",
        cmds=["python", "deploy.py"],
        **default_pod_kwargs,
    )

    # Define workflow
    train_model >> evaluate_model >> deploy_model
