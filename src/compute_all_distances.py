import numpy as np

path_file_coordinates = r"D:\dydaktyka\zastosowania_fotogrametrii\ortofasada\nikon_data\gcp2.txt"
path_file_output_distances = r"D:\dydaktyka\zastosowania_fotogrametrii\ortofasada\nikon_data\distances.txt"

coordinates = np.loadtxt(path_file_coordinates, delimiter=' ', dtype=float)

rows = coordinates.shape[0]
file_distances = open(path_file_output_distances,'w')
for row1 in range(0,rows):
    for row2 in range(row1+1,rows):
        file_distances.write("%d,%d," % (int(coordinates[row1,0]), int(coordinates[row2,0] )))
        diff = coordinates[row1,1:4] - coordinates[row2,1:4] 
        distance = np.linalg.norm(diff)
        file_distances.write("%.4f\n" % distance)    
file_distances.close()