import cv2
import numpy as np

def scan_qr_code():
    """
    Opens the default camera, scans for QR codes, prints the content,
    and returns the content when a QR code is detected.
    """
    print("正在打开摄像头进行二维码识别...")
    print("按 'q' 键退出识别。")
    
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("无法打开摄像头")
        return None

    detector = cv2.QRCodeDetector()

    while True:
        ret, frame = cap.read()
        if not ret:
            print("无法接收摄像头画面")
            break

        # 检测并解码
        data, bbox, straight_qrcode = detector.detectAndDecode(frame)

        if data:
            print(f"二维码内容识别成功: {data}")
            # 画出二维码的边框（可选，为了视觉效果）
            if bbox is not None:
                n = len(bbox[0])
                for i in range(n):
                    cv2.line(frame, tuple(bbox[0][i].astype(int)), tuple(bbox[0][(i+1) % n].astype(int)), (0, 255, 0), 3)
            
            # 显示最后一眼识别成功的画面，暂停一下给用户看清楚
            cv2.imshow('QR Code Scanner', frame)
            cv2.waitKey(500) 
            break

        cv2.imshow('QR Code Scanner', frame)

        # 按 'q' 键退出
        if cv2.waitKey(1) & 0xFF == ord('q'):
            print("用户取消识别")
            break

    cap.release()
    cv2.destroyAllWindows()
    return data

if __name__ == "__main__":
    scan_qr_code()
