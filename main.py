import cv2
import sys
import numpy as np
import torch
from ultralytics import YOLO

from qr import scan_qr_code

def main():
    print("-" * 30)
    print(f"Python 版本: {sys.version.split()[0]}")
    print(f"OpenCV 版本: {cv2.__version__}")
    
    # 测试 NumPy (OpenCV 通常会自动安装它)
    try:
        # 创建一个 100x100 的黑色图像
        img = np.zeros((100, 100, 3), dtype=np.uint8)
        # cv2.imshow("demo",img) # 注释掉，避免阻塞
        # cv2.waitKey()
        print(" NumPy 配合正常，虚拟图像创建成功。")
    except Exception as e:
        print(f" 出错: {e}")
    print("-" * 30)

    # 调用二维码识别功能
    print("准备启动二维码识别...")
    scan_qr_code()

def check_environment():
    print("-" * 30)
    # 1. 检查 PyTorch 版本和 GPU
    print(f"PyTorch 版本: {torch.__version__}")

    if torch.cuda.is_available():
        print(" GPU 状态: 可用!")
        print(f"   显卡型号: {torch.cuda.get_device_name(0)}")
        print(f"   CUDA 版本: {torch.version.cuda}")
    else:
        print(" GPU 状态: 不可用 (正在使用 CPU)")
        # 如果这里打印不可用，说明第三步没装对，或者驱动有问题

    print("-" * 30)

    # 2. 测试 YOLO11
    # 第一次运行会自动下载 yolov11n.pt 模型文件
    print("正在加载 YOLO11 模型...")
    try:
        model = YOLO("yolo11n.pt")
        print(" YOLO11 模型加载成功！")
        print("环境配置完美完成。")
    except Exception as e:
        print(f" YOLO 加载失败: {e}")

    
if __name__ == "__main__":
    
    check_environment()
    main()


