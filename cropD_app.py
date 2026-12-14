import tkinter as tk
from tkinter import filedialog, ttk
from PIL import Image, ImageTk
import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
import pyttsx3
import threading

# =========================
# LOAD MODEL
# =========================
model = load_model("crop_disease_model.h5")

# =========================
# CLASS NAMES
# =========================
class_names = [
    "Pepper bell Bacterial spot",
    "Pepper bell Healthy",
    "Potato Early blight",
    "Potato Late blight",
    "Potato Healthy",
    "Tomato Bacterial spot",
    "Tomato Early blight",
    "Tomato Late blight",
    "Tomato Leaf Mold",
    "Tomato Septoria leaf spot",
    "Tomato Spider mites",
    "Tomato Target Spot",
    "Tomato Yellow Leaf Curl Virus",
    "Tomato Mosaic Virus",
    "Tomato Healthy"
]

# =========================
# TREATMENTS
# =========================
treatments = {

    "Pepper bell Bacterial spot": {
        "low": {"product": "Copper Oxychloride", "usage": "2g/L spray weekly"},
        "medium": {"product": "Kocide 2000", "usage": "2g/L spray"},
        "high": {"product": "Streptomycin", "usage": "Use as per label"}
    },

    "Pepper bell Healthy": {
        "low": {"product": "No treatment", "usage": "Maintain proper care"},
        "medium": {"product": "No treatment", "usage": "Maintain proper care"},
        "high": {"product": "No treatment", "usage": "Maintain proper care"}
    },

    "Potato Early blight": {
        "low": {"product": "Mancozeb", "usage": "2g/L spray"},
        "medium": {"product": "Chlorothalonil", "usage": "2g/L spray"},
        "high": {"product": "Azoxystrobin", "usage": "1ml/L spray"}
    },

    "Potato Late blight": {
        "low": {"product": "Mancozeb", "usage": "2g/L"},
        "medium": {"product": "Ridomil Gold", "usage": "2.5g/L"},
        "high": {"product": "Metalaxyl + Mancozeb", "usage": "High effectiveness spray"}
    },

    "Potato Healthy": {
        "low": {"product": "No treatment", "usage": "Maintain irrigation"},
        "medium": {"product": "No treatment", "usage": "Maintain irrigation"},
        "high": {"product": "No treatment", "usage": "Maintain irrigation"}
    },

    "Tomato Bacterial spot": {
        "low": {"product": "Copper Oxychloride", "usage": "Spray weekly"},
        "medium": {"product": "Kocide 2000", "usage": "2g/L"},
        "high": {"product": "Streptomycin", "usage": "Use as directed"}
    },

    "Tomato Early blight": {
        "low": {"product": "Mancozeb", "usage": "2g/L"},
        "medium": {"product": "Chlorothalonil", "usage": "Spray regularly"},
        "high": {"product": "Azoxystrobin", "usage": "1ml/L"}
    },

    "Tomato Late blight": {
        "low": {"product": "Mancozeb", "usage": "2g/L"},
        "medium": {"product": "Ridomil Gold", "usage": "2.5g/L"},
        "high": {"product": "Metalaxyl", "usage": "Use as per label"}
    },

    "Tomato Leaf Mold": {
        "low": {"product": "Neem Oil", "usage": "Spray weekly"},
        "medium": {"product": "Chlorothalonil", "usage": "2g/L"},
        "high": {"product": "Azoxystrobin", "usage": "1ml/L"}
    },

    "Tomato Septoria leaf spot": {
        "low": {"product": "Mancozeb", "usage": "2g/L"},
        "medium": {"product": "Chlorothalonil", "usage": "2g/L"},
        "high": {"product": "Azoxystrobin", "usage": "1ml/L"}
    },

    "Tomato Spider mites": {
        "low": {"product": "Neem Oil", "usage": "5ml/L"},
        "medium": {"product": "Insecticidal Soap", "usage": "Spray leaves"},
        "high": {"product": "Abamectin", "usage": "Use as per label"}
    },

    "Tomato Target Spot": {
        "low": {"product": "Mancozeb", "usage": "2g/L"},
        "medium": {"product": "Chlorothalonil", "usage": "2g/L"},
        "high": {"product": "Azoxystrobin", "usage": "1ml/L"}
    },

    "Tomato Yellow Leaf Curl Virus": {
        "low": {"product": "Neem Oil", "usage": "Control whiteflies"},
        "medium": {"product": "Imidacloprid", "usage": "Spray as directed"},
        "high": {"product": "Thiamethoxam", "usage": "Use as per label"}
    },

    "Tomato Mosaic Virus": {
        "low": {"product": "No chemical cure", "usage": "Remove infected plants"},
        "medium": {"product": "No chemical cure", "usage": "Sanitize tools"},
        "high": {"product": "No chemical cure", "usage": "Prevent spread"}
    },

    "Tomato Healthy": {
        "low": {"product": "No treatment", "usage": "Maintain care"},
        "medium": {"product": "No treatment", "usage": "Maintain care"},
        "high": {"product": "No treatment", "usage": "Maintain care"}
    }
}

IMG_SIZE = 224

# =========================
# TEXT TO SPEECH
# =========================
def speak(text):
    def run():
        engine = pyttsx3.init()
        engine.say(text)
        engine.runAndWait()
    threading.Thread(target=run).start()

# =========================
# PREDICTION
# =========================
def predict_image(file_path):

    status_label.config(text="Analyzing image...")

    img = image.load_img(file_path, target_size=(IMG_SIZE, IMG_SIZE))
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0) / 255.0

    pred = model.predict(img_array)[0]

    class_index = np.argmax(pred)
    confidence = np.max(pred) * 100
    result = class_names[class_index]

    treatment = treatments.get(result, {})

    low = treatment.get("low", {})
    medium = treatment.get("medium", {})
    high = treatment.get("high", {})

    speak(f"{result} detected. Showing treatment options.")

    result_label.config(text=f"Prediction: {result}")
    confidence_label.config(text=f"Confidence: {confidence:.2f}%")
    confidence_bar["value"] = confidence

    solution_text.config(state="normal")
    solution_text.delete("1.0", tk.END)

    solution_text.insert(tk.END,
        f"LOW Budget:\n{low.get('product','N/A')} → {low.get('usage','N/A')}\n\n"
        f"MEDIUM Budget:\n{medium.get('product','N/A')} → {medium.get('usage','N/A')}\n\n"
        f"HIGH Budget:\n{high.get('product','N/A')} → {high.get('usage','N/A')}"
    )

    solution_text.config(state="disabled")

    status_label.config(text="Prediction Complete")

# =========================
# UPLOAD IMAGE
# =========================
def upload_image():
    file_path = filedialog.askopenfilename(
        filetypes=[("Image Files", "*.jpg *.jpeg *.png")]
    )

    if not file_path:
        return

    # 🔥 IMAGE SIZE REDUCED HERE
    img = Image.open(file_path).resize((220, 220))
    img_tk = ImageTk.PhotoImage(img)

    image_label.config(image=img_tk)
    image_label.image = img_tk

    predict_image(file_path)

# =========================
# RESET
# =========================
def reset_app():
    image_label.config(image="")
    result_label.config(text="Upload image to detect disease")
    confidence_label.config(text="")
    confidence_bar["value"] = 0

    solution_text.config(state="normal")
    solution_text.delete("1.0", tk.END)
    solution_text.config(state="disabled")

    status_label.config(text="System Ready")

# =========================
# GUI WINDOW
# =========================
root = tk.Tk()
root.title("Crop Disease Detection System")
root.geometry("850x750")
root.configure(bg="#E8F5E9")

# TITLE
tk.Label(root,
         text="AI Crop Disease Detection",
         font=("Helvetica", 24, "bold"),
         bg="#E8F5E9",
         fg="#1B5E20").pack(pady=15)

# BUTTONS
btn_frame = tk.Frame(root, bg="#E8F5E9")
btn_frame.pack()

ttk.Button(btn_frame, text="Upload Image", command=upload_image).grid(row=0, column=0, padx=10)
ttk.Button(btn_frame, text="Reset", command=reset_app).grid(row=0, column=1, padx=10)

# IMAGE
image_label = tk.Label(root, bg="#E8F5E9")
image_label.pack(pady=10)

# RESULT
result_label = tk.Label(root,
                        font=("Helvetica", 16, "bold"),
                        bg="#E8F5E9")
result_label.pack()

confidence_label = tk.Label(root, bg="#E8F5E9")
confidence_label.pack()

confidence_bar = ttk.Progressbar(root,
                                 length=400,
                                 mode="determinate")
confidence_bar.pack(pady=10)

# SOLUTION CARD
solution_frame = tk.Frame(root, bg="#E8F5E9", bd=2, relief="groove")
solution_frame.pack(pady=15, padx=20, fill="x")

tk.Label(solution_frame,
         text="Treatment Options (All Budgets)",
         font=("Helvetica", 14, "bold"),
         bg="#E8F5E9",
         fg="#1B5E20").pack(pady=5)

solution_text = tk.Text(solution_frame,
                        height=10,
                        font=("Helvetica", 12),
                        wrap="word",
                        bd=0,
                        bg="#F9FFF9")
solution_text.pack(padx=10, pady=10, fill="x")
solution_text.config(state="disabled")

# STATUS
status_label = tk.Label(root,
                        text="System Ready",
                        font=("Helvetica", 11),
                        bg="#E8F5E9",
                        fg="gray")
status_label.pack(pady=10)

# RUN
root.mainloop()