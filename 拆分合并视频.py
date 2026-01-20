#使用本机cyclegan环境
import cv2
import os

def split_video_into_frames(video_path, output_path):
    # 打开视频文件
    video = cv2.VideoCapture(video_path)
    
    # 确定视频的帧率
    fps = video.get(cv2.CAP_PROP_FPS)
    
    # 检查视频是否成功打开
    if not video.isOpened():
        print("无法打开视频文件")
        return
    
    frame_count = 0
    
    while True:
        # 读取视频的一帧
        ret, frame = video.read()
        
        if not ret:
            # 读取失败，视频已经结束
            break
        
        # 保存帧到输出路径
        frame_output_path = f"{output_path}\\frame_{frame_count}.jpg"
        print(frame_output_path)
        cv2.imwrite(frame_output_path, frame)
        
        frame_count += 1
        
    # 关闭视频对象
    video.release()
    
    print(f"成功将视频拆分为 {frame_count} 帧")


def images_to_video(image_folder, output_path, fps):
    # 获取图像文件夹中的所有图像文件
    image_files = [f for f in os.listdir(image_folder) if f.endswith(".jpg") or f.endswith(".png")]
    
    # 对图像文件按照数字顺序进行排序
    image_files.sort(key=lambda x: int(x.split("_")[1].split(".")[0]))
    
    # 获取第一张图像的宽度和高度
    first_image = cv2.imread(os.path.join(image_folder, image_files[0]))
    height, width, _ = first_image.shape
    
    # 创建视频编码器
    fourcc = cv2.VideoWriter_fourcc(*"mp4v")  # 可根据需要更改编码器
    video = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
    
    # 将每个图像写入视频
    for image_file in image_files:
        image_path = os.path.join(image_folder, image_file)
        print(image_path)
        image = cv2.imread(image_path)
        video.write(image)
    
    # 关闭视频编码器
    video.release()
    
    print(f"成功将图像编码为视频: {output_path}")
if __name__ == "__main__":
    # #将视频切成图片
    # # 设置输入视频文件路径和输出帧的存储路径,！注意要用\\
    # video_path = "D:\\xjtu\\video-cyclegan-main\\output_part1.mp4"
    # output_path = "D:\\xjtu\\video-cyclegan-main\\output\\test"
    # # 调用函数拆分视频为帧
    # split_video_into_frames(video_path, output_path)
    #将图片合并成视频
    # 设置图像文件夹路径、输出视频路径和帧率
    image_folder = r"D:\xjtu\UniST-main\videodataset\videoday\03"
    output_path = r"D:\xjtu\UniST-main\videodataset\videoday\03\03.mp4"
    fps = 20

    # 调用函数将图像编码为视频
    images_to_video(image_folder, output_path, fps)

