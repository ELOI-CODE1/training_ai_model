import torch, sklearn, matplotlib;
import sys;

print(sys.executable)
print(torch.__file__)
print("pytorch version:", torch.__version__)
print("CUDA: ", torch.cuda.is_available())
print('All packages work') 