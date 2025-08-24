from PIL import Image, ImageTk
from tkinter import *
from tkinter import filedialog
from Preprocess import enhance_image_contrast
from Getface import detect_faces, remove_background_with_face_detection
import cv2
import os
import numpy as np

face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_alt.xml')

person_images = [cv2.imdecode(np.frombuffer(open(os.path.join('goal', filename), 'rb').read(), np.uint8), cv2.IMREAD_COLOR) for filename in os.listdir('goal') if filename.endswith('.jpg')]
person_names = [os.path.splitext(filename)[0] for filename in os.listdir('goal') if filename.endswith('.jpg')]


def face_recognition(num):
    if num < len(images):
        cap = images[num]
        frame = cv2.resize(cap, (1024, 768))

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)

        for (x, y, w, h) in faces:
            found_person = False
            for i in range(len(person_images)):
                person_image = person_images[i]
                person_name = person_names[i]

                person_gray = cv2.cvtColor(person_image, cv2.COLOR_BGR2GRAY)
                match = cv2.matchTemplate(gray[y:y + h, x:x + w], person_gray, cv2.TM_CCOEFF_NORMED)
                if threshold[num] < match.max() < threshold[num] + 0.01:
                    found_person = True
                    cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 1)
                    cv2.putText(frame, person_name, (x, y - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
                    break

        cv2.imshow('Dip_face-recognition', frame)
        cv2.waitKey(0)
    else:
        print("Invalid image index.")


def preprocess():

    input_path = "goal/target.jpg"
    output_path = "target_contrast.jpg"
    contrast_factor = 2.0

    enhance_image_contrast(input_path, output_path, contrast_factor)
    print("Already Done!")


def Getface():
    contrast_image_path = "target_contrast.jpg"  # 对比度增强后的图像路径
    output_image_path = "target_without_background.jpg"  # 输出去除背景的图像路径

    # 去除背景并保存结果
    remove_background_with_face_detection(contrast_image_path, output_image_path)
    print("Already Done!")

photo = None
threshold = [0.615, 0.6, 0.68, 0.803, 0.69, 0.795, 0.803, 0.627]
images = []
root = Tk()
root.title("face-recognition-and-location")
root.geometry('400x300')
root.configure(bg='black')
lb = Label(root)
lb.place(x=100, y=0, height=20, width=200)


def select_pic():
    file_path = filedialog.askopenfilename(title="Select an image", filetypes=[("Image files", "*.jpg;*.png;*.jpeg")])
    if file_path and os.path.exists(file_path):
        lb.config(text=file_path)
        img = cv2.imread(file_path)
        images.append(img)
    else:
        print("Invalid file path or file not found.")


def exit_program():
    root.destroy()


def run(n):
    face_recognition(n)


# 创建按钮，选择图像
btn1 = Button(root, text="Select Image", command=select_pic)
btn1.place(x=150, y=10, height=40, width=100)

# 创建按钮，执行预处理
btn3 = Button(root, text="Preprocess", command=preprocess)
btn3.place(x=150, y=70, height=40, width=100)

# 创建按钮，执行人脸分割
btn4 = Button(root, text="Getface", command=Getface)
btn4.place(x=150, y=130, height=40, width=100)

# 创建按钮，执行人脸识别
btn2 = Button(root, text="Find", command=lambda: run(len(images) - 1))
btn2.place(x=150, y=190, height=40, width=100)

# 创建退出按钮
exit_button = Button(root, text="Exit", command=exit_program)
exit_button.place(x=150, y=250, height=40, width=100)

editor_label = Label(root, text="Editor:")
editor_label.place(x=280, y=280, height=20, width=40)

editor_name = "JaleChan"
editor_text = Label(root, text=editor_name)
editor_text.place(x=320, y=280, height=20, width=80)


root.mainloop()
cv2.destroyAllWindows()
