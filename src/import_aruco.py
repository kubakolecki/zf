import PhotoScan
import Metashape

chunk = PhotoScan.app.document.chunk
path = r"D:\dydaktyka\zastosowania_fotogrametrii\ortofasada\nikon_data\foto_NikonD5600\undistorted\aruco_image_coordinates_refined.txt"
file = open(path, "rt")  # input file
counter = 0
eof = False
line = file.readline()
if not len(line):
    eof = True

while not eof:

    sp_line = line.rsplit(",", 3)  # splitting read line by four parts
    #BELOW ADDING 0.5 PIXEL: because of difference in convention of coordinate system between Metashape and OpenCV
    y = float(sp_line[3])+0.5  # y- coordinate of the current projection in pixels, 
    x = float(sp_line[2])+0.5  # x- coordinate of the current projection in pixels
    path = sp_line[0]  # camera label
    marker_name = sp_line[1]  # marker label
    #print("trying to add marker ", marker_name)
    flag = 0
    for i in range(len(chunk.cameras)):
        #print(chunk.cameras[i].label)
        if chunk.cameras[i].label == path:  # searching for the camera

            for j in range(
                    len(chunk.markers)):  # searching for the marker (comparing with all the marker labels in chunk)
                if chunk.markers[j].label == marker_name:
                    chunk.markers[j].projections[chunk.cameras[i]] = PhotoScan.Marker.Projection(
                        PhotoScan.Vector([x, y]), True)  # setting up marker projection of the correct photo)
                    flag = 1
                    counter = counter + 1
                    break

            if not flag:
                marker = chunk.addMarker()
                marker.label = marker_name
                marker.projections[chunk.cameras[i]] = PhotoScan.Marker.Projection(PhotoScan.Vector([x, y]), True)
            break

    line = file.readline()  # reading the line from input file
    if not len(line):
        eof = True
        break  # EOF

file.close()
print("Markers import finished.\n")
print("Imported ", counter, " image measurements")