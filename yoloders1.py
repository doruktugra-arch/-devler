from ultralytics import YOLO

model = YOLO('yolov8n.pt')
#sonuc = model.predict(source=r"C:\Users\Doruk\Desktop\images.jpg", save=True)
#sonuc = model.predict(source=r"C:\Users\Doruk\Desktop\Veri\YOLO\bir-insan-terbiyecisi-olarak-kedi-46326-5.jpg", save=True)
sonuc = model.predict(source=0, save=True)