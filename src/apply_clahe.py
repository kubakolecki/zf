import cv2
import os

image_directory = r"D:\dydaktyka\zastosowania_fotogrametrii\ortofasada\images\20251029_mavic"
image_directory_output = r"D:\dydaktyka\zastosowania_fotogrametrii\ortofasada\images\20251029_mavic_clahe"
valid_ext = ['.jpg', '.JPG', '.png', '.PNG']
file_names = [f for f in os.listdir(image_directory) if os.path.isfile(os.path.join(image_directory, f))]

for file_name in file_names:
    root_name, ext = os.path.splitext(file_name)
    if not ext in valid_ext:
        continue
    path_file_image = os.path.join(image_directory, file_name)
    image = cv2.imread(path_file_image)

    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    h, s, v = cv2.split(hsv)
    clahe = cv2.createCLAHE(clipLimit=1.0)
    v_clahe = clahe.apply(v)
    hsv_clahe = cv2.merge([h, s, v_clahe])
    img_clahe_bgr = cv2.cvtColor(hsv_clahe, cv2.COLOR_HSV2BGR)

    path_file_output = os.path.join(image_directory_output, root_name + "_clahe" + ext)
    print(path_file_output)
    cv2.imwrite(path_file_output, img_clahe_bgr)



