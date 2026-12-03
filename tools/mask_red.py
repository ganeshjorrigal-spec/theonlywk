import cv2, numpy as np, sys
src, dst = sys.argv[1], sys.argv[2]
cap = cv2.VideoCapture(src); fps = cap.get(5); w=int(cap.get(3)); h=int(cap.get(4))
out = cv2.VideoWriter('/tmp/mr.mp4', cv2.VideoWriter_fourcc(*'mp4v'), fps, (w,h))
k = np.ones((7,7),np.uint8); n=0
while True:
    ok, f = cap.read()
    if not ok: break
    hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV)
    m1 = cv2.inRange(hsv, (0,90,90), (10,255,255)) | cv2.inRange(hsv, (170,90,90), (180,255,255))
    roi = np.zeros_like(m1); roi[470:700, 150:440] = 255; roi[480:700, 1170:1280] = 255
    m = cv2.dilate(m1 & roi, k, iterations=2)
    if m.any(): f = cv2.inpaint(f, m, 7, cv2.INPAINT_TELEA); n+=1
    out.write(f)
out.release(); print('frames masked', n)
