import torch

print(f"PyTorch 版本: {torch.__version__}")

# 1. 檢查一般 NVIDIA (CUDA) GPU
cuda_available = torch.cuda.is_available()
print(f"CUDA (NVIDIA GPU) 是否可用: {cuda_available}")

if cuda_available:
    print(f"GPU 數量: {torch.cuda.device_count()}")
    print(f"當前 GPU 名稱: {torch.cuda.get_device_name(0)}")

# 2. 如果你是 Mac 晶片 (M1/M2/M3/M4) 檢查 MPS
elif hasattr(torch.backends, "mps") and torch.backends.mps.is_available():
    print("M系列 Mac GPU (MPS) 是否可用: True")
    
else:
    print("❌ 目前只能使用 CPU 運算")