import cv2
import numpy as np
import os as os
import copy as copy

valid_ext = ['.jpg', '.JPG', '.png', '.PNG']
path_aruco_images = r'D:\dydaktyka\zastosowania_fotogrametrii\ortofasada\nikon_data\foto_NikonD5600\undistorted'
valid_ids = [120, 121, 134]

file_names = [f for f in os.listdir(path_aruco_images) if os.path.isfile(os.path.join(path_aruco_images, f))]

#dictionary = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_ARUCO_ORIGINAL)
dictionary = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_250)
corner_subpix_win_size = 19


path_file_aruco_image_coordinates = os.path.join(path_aruco_images, 'aruco_image_coordinates.txt')
path_file_aruco_image_coordinates_refined = os.path.join(path_aruco_images, 'aruco_image_coordinates_refined.txt')
file_aruco_image_coordinates = open(path_file_aruco_image_coordinates, 'w')
file_aruco_image_coordinates.write("file_name,marker_id,corner_id,x,y\n")
file_aruco_image_coordinates_refined = open(path_file_aruco_image_coordinates_refined, 'w')
file_aruco_image_coordinates_refined.write("file_name,marker_id,corner_id,x,y\n")

path_directory_corners = os.path.join(path_aruco_images, 'aruco')

criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.001)

if not os.path.exists(path_directory_corners):
    os.makedirs(path_directory_corners)

parameters = cv2.aruco.DetectorParameters()
#parameters.adaptiveThreshConstant = 10
#parameters.useAruco3Detection = True
#parameters.polygonalApproxAccuracyRate = 0.04
#parameters.adaptiveThreshWinSizeMax = 27
#parameters.adaptiveThreshWinSizeMin = 3
#parameters.adaptiveThreshWinSizeStep = 7
#parameters.errorCorrectionRate = 0.6
#parameters.maxErroneousBitsInBorderRate = 0.5
#parameters.maxMarkerPerimeterRate = 8.0
#parameters.minMarkerPerimeterRate = 0.008
#parameters.minCornerDistanceRate = 0.025
#parameters.minGroupDistance = 0.10
#parameters.minMarkerDistanceRate = 0.02
#parameters.minOtsuStdDev = 1.0
#parameters.polygonalApproxAccuracyRate = 0.015
#parameters.cornerRefinementMethod = cv2.aruco.CORNER_REFINE_SUBPIX

#arucoDetector = cv2.aruco.ArucoDetector(dictionary, parameters)

for file_name in file_names:
    root_name, ext = os.path.splitext(file_name)  
    if not ext in valid_ext:
        continue
    print(f"processing image {root_name}")
    path_file_image = os.path.join(path_aruco_images, file_name)
    image = cv2.imread(path_file_image)
    image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    image = cv2.equalizeHist(image)

    #clahe = cv2.CLAHE(clipLimit=5.0)
    #image = clahe.apply(image)
    #image = cv2.resize(image, None, fx=2.0, fy=2.0, interpolation=cv2.INTER_LINEAR)


    #print(f"image_shape = {image.shape}")
    #best_adaptive_thresh = 9
    #highest_number_of_markers = 0
    dict_of_detected_markers = {}
    for adaptiveThresh in range(3,18):
        parameters.adaptiveThreshConstant = adaptiveThresh
        arucoDetector = cv2.aruco.ArucoDetector(dictionary, parameters)
        corners, ids, rejected = arucoDetector.detectMarkers(image)
        if ids is None:
            continue
        for c, id in zip(corners, ids):
            #print(f"placing marker id={id[0]} into dict")
            dict_of_detected_markers[id[0]] = copy.copy(c)      
        #number_of_detected_markers = 0 if ids is None else len(ids)
        #if number_of_detected_markers > highest_number_of_markers:
        #    highest_number_of_markers = number_of_detected_markers
        #    best_adaptive_thresh = adaptiveThresh
        #print(f"for image {file_name} with adaptiveThreshConstant={adaptiveThresh}, detected {0 if ids is None else len(ids)} markers")
    #parameters.adaptiveThreshConstant = best_adaptive_thresh
    #arucoDetector = cv2.aruco.ArucoDetector(dictionary, parameters)
    #corners, ids, rejected = arucoDetector.detectMarkers(image)
    #print(f"for image {file_name} detected {0 if ids is None else len(ids)} markers, {best_adaptive_thresh=} ")
    #print(len(dict_of_detected_markers))
    #print("ids:")
    #print(corners)

    #now we have a dictionary of detected markers, we need to reconstruct corners and ids arrays to operate in native opencv aruco formats
    corners = []
    ids = []
    for marker_id in dict_of_detected_markers.keys():
        ids.append([marker_id])
        corners.append(dict_of_detected_markers[marker_id])
    ids = np.array(ids)


    #if ids is not None:
    #    #image_markers = cv2.aruco.drawDetectedMarkers(cv2.cvtColor(image, cv2.COLOR_GRAY2BGR), corners, ids, borderColor=(0, 0 , 255))
    #    image_markers = cv2.aruco.drawDetectedMarkers(image, corners, ids, borderColor=(0, 0 , 255))
    #    cv2.imwrite(os.path.join(path_directory_corners, f"{root_name}_aruco{ext}"), image_markers)
    #else:
    #    print("No markers detected")

    corners_refined = corners   

    for i, marker_id in enumerate(ids):
        if ids is None:
            continue
        if marker_id[0] not in valid_ids:
            continue

        #subpixellation refinement
        corner_points = corners[i][0]
        corner_points_refined = cv2.cornerSubPix(image, corner_points, (corner_subpix_win_size, corner_subpix_win_size), (-1, -1), criteria)
        corner_points_refined = cv2.cornerSubPix(image, corner_points_refined, (9, 9), (-1, -1), criteria)
        corners_refined[i][0] = corner_points_refined

        #print(f"marker_id = {marker_id[0]}, corner_points = {corner_points_refined}")   

        for j in range(4):
            x = corners[i][0][j][0]
            y = corners[i][0][j][1]
            file_aruco_image_coordinates.write(f"{file_name},{marker_id[0]}{j},{x},{y}\n")
            x = corners_refined[i][0][j][0]
            y = corners_refined[i][0][j][1]
            file_aruco_image_coordinates_refined.write(f"{file_name},{marker_id[0]}{j},{x},{y}\n")

    if ids is not None:
        image_markers = cv2.aruco.drawDetectedMarkers(cv2.cvtColor(image, cv2.COLOR_GRAY2BGR), corners_refined, ids, borderColor=(0, 0 , 255))
        cv2.imwrite(os.path.join(path_directory_corners, f"{root_name}_aruco_refined{ext}"), image_markers)

file_aruco_image_coordinates.close()
file_aruco_image_coordinates_refined.close()
   