import torch, torchvision, time
import torch_directml

# 1. Initialize DirectML device
dml_device = torch_directml.device()
print(f"PyTorch: {torch.__version__} | DirectML Available: {torch_directml.is_available()}")
print(f"Executing on: {dml_device}")

# 2. Move model to the RX 6600
m = torchvision.models.mobilenet_v3_large().to(dml_device).eval()

# 3. Move input tensor to the RX 6600
x = torch.randn(8, 3, 224, 224).to(dml_device)     # one clip = 8 frames

with torch.no_grad():
    # Warm-up
    out = m(x)
    out.cpu()                                      # Force sync for warm-up
    
    # Timed run
    t = time.time()
    out = m(x)
    out.cpu()                                      # Force sync to measure true compute time
    dt = time.time() - t

print(f"forward, 1 clip (8 frames): {dt:.3f}s")
print(f"rough training time per epoch for N clips = N * {dt*3:.2f}s (backward costs about 2x forward)")