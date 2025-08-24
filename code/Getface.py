import dlib
import cv2
import numpy as np

def detect_faces(image_path):
    """
    使用 dlib 进行面部检测

    Parameters:
        image_path (str): 图像文件路径

    Returns:
        faces (list): 检测到的面部矩形列表
    """
    # 加载图像
    image = dlib.load_rgb_image(image_path)

    # 初始化面部检测器
    detector = dlib.get_frontal_face_detector()

    # 进行面部检测
    faces = detector(image)

    return faces

def remove_background_with_face_detection(input_image_path, output_image_path):
    """
    使用面部检测去除图像背景

    Parameters:
        input_image_path (str): 输入图像文件路径
        output_image_path (str): 输出去除背景的图像文件路径
    """
    # 进行面部检测
    faces = detect_faces(input_image_path)

    # 加载图像
    image = cv2.imread(input_image_path)

    # 创建一个与图像相同大小的掩码
    mask = np.zeros_like(image)

    # 在掩码上绘制面部区域
    for face in faces:
        left, top, right, bottom = face.left(), face.top(), face.right(), face.bottom()
        cv2.rectangle(mask, (left, top), (right, bottom), (255, 255, 255), thickness=cv2.FILLED)

    # 将原始图像与掩码相乘，去除背景
    result = cv2.bitwise_and(image, mask)

    # 保存结果图像
    cv2.imwrite(output_image_path, result)

if __name__ == "__main__":
    contrast_image_path = "Goalface_contrast.jpg"  # 对比度增强后的图像路径
    output_image_path = "Goalface_without_background.jpg"  # 输出去除背景的图像路径

    # 去除背景并保存结果
    remove_background_with_face_detection(contrast_image_path, output_image_path)
