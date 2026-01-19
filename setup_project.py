# import os
# import pathlib

# # Define the base path
# base_path = pathlib.Path("d:/development/python/health_ai_project")

# # Define directories to create
# directories = [
#     "datasets/raw/dicom",
#     "datasets/raw/images_original",
#     "datasets/yolo/images/train",
#     "datasets/yolo/images/val",
#     "datasets/yolo/images/test",
#     "datasets/yolo/labels/train",
#     "datasets/yolo/labels/val",
#     "datasets/yolo/labels/test",
#     "datasets/classification/train/benign",
#     "datasets/classification/train/malignant",
#     "datasets/classification/val",
#     "datasets/classification/test",
#     "models/yolov8/weights",
#     "models/bixbcnet96/weights",
#     "experiments/ablation",
#     "experiments/logs",
#     "results/figures",
#     "results/tables",
#     "results/confusion_matrices",
#     "configs",
#     "pipelines",
#     "evaluation",
#     "explainability",
#     "deployment",
# ]

# # Define files to create
# files = [
#     "datasets/yolo/data.yaml",
#     "models/yolov8/train.py",
#     "models/yolov8/infer.py",
#     "models/bixbcnet96/model.py",
#     "models/bixbcnet96/train.py",
#     "models/bixbcnet96/test.py",
#     "pipelines/roi_extraction.py",
#     "pipelines/end_to_end.py",
#     "pipelines/inference.py",
#     "evaluation/detection_metrics.py",
#     "evaluation/classification_metrics.py",
#     "evaluation/plots.py",
#     "explainability/gradcam.py",
#     "explainability/visualize.py",
#     "deployment/fastapi_app.py",
#     "deployment/requirements.txt",
#     "configs/yolo.yaml",
#     "configs/bixbcnet.yaml",
#     "README.md",
#     "requirements.txt"
# ]

# def create_structure():
#     # Create directories
#     for dir_path in directories:
#         full_path = base_path / dir_path
#         full_path.mkdir(parents=True, exist_ok=True)
#         print(f"Created directory: {full_path}")

#     # Create files
#     for file_path in files:
#         full_path = base_path / file_path
#         # Ensure parent directory exists for files too, just in case
#         full_path.parent.mkdir(parents=True, exist_ok=True)
#         if not full_path.exists():
#             full_path.touch()
#             print(f"Created file: {full_path}")
#         else:
#             print(f"File already exists: {full_path}")

# if __name__ == "__main__":
#     create_structure()
