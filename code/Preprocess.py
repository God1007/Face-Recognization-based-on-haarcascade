from PIL import Image, ImageEnhance

def enhance_image_contrast(input_image_path, output_image_path, contrast_factor):
    """
    对图像进行对比度增强，并保存结果

    Parameters:
        input_image_path (str): 输入图像文件路径
        output_image_path (str): 输出图像文件路径
        contrast_factor (float): 对比度增加因子，可以调整此值
    """
    # 打开图像文件
    image = Image.open(input_image_path)

    # 创建对比度增强器
    enhancer = ImageEnhance.Contrast(image)

    # 对比度增强，并保存结果
    new_image = enhancer.enhance(contrast_factor)
    new_image.save(output_image_path)

# 示例用法
if __name__ == "__main__":
    input_image_path = "data/Goalface.jpg"
    output_image_path = "Goalface_contrast.jpg"
    contrast_factor = 1.5

    enhance_image_contrast(input_image_path, output_image_path, contrast_factor)
