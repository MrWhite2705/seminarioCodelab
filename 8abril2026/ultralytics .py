from ultralytics import YOLO

model = YOLO("yolo26n.pt")

results = model.predict(source= r"C:\Users\Estudiante 19\Desktop\ManuelRoa\proyectoFinal\8abril2026\dataset\train")  # Can also use video, directory, URL, etc.

# Display the results
results[0].show()  # Show the first image results
