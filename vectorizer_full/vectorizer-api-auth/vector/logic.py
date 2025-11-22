# lightweight vectorizer wrapper using OpenCV + svgwrite
import io
from PIL import Image
import numpy as np
import cv2
import svgwrite
import os
os.makedirs('tmp', exist_ok=True)

def vectorize_filelike(file_bytes, save_path=None):
    img = Image.open(io.BytesIO(file_bytes)).convert('RGB')
    # simple pipeline (grayscale, blur, threshold, contours)
    gray = np.array(img.convert('L'))
    gray = cv2.GaussianBlur(gray, (5,5), 0)
    th = cv2.adaptiveThreshold(gray,255,cv2.ADAPTIVE_THRESH_GAUSSIAN_C,cv2.THRESH_BINARY,11,2)
    th = 255 - th
    contours, _ = cv2.findContours(th, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    h,w = th.shape
    dwg = svgwrite.Drawing(size=(w,h))
    for cnt in contours:
        epsilon = 0.002 * cv2.arcLength(cnt, True)
        approx = cv2.approxPolyDP(cnt, epsilon, True)
        if approx.shape[0] < 3:
            continue
        pts = [(int(p[0][0]), int(p[0][1])) for p in approx]
        path = 'M ' + ' L '.join(f'{x} {y}' for x,y in pts) + ' Z'
        dwg.add(dwg.path(d=path, fill='black', stroke='none'))
    if save_path:
        dwg.saveas(save_path)
        return save_path
    return dwg.tostring()
