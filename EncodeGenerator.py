# ❌ Remove this line - it's wrong and unused
from encodings.utf_7 import encode

# ✅ Your file should start like this:
import cv2
import face_recognition
import pickle
import os

folderPath = 'Images'
PathList = os.listdir(folderPath)
print(PathList)
imgList = []
studentsIds = []

for path in PathList:
    imgList.append(cv2.imread(os.path.join(folderPath, path)))
    studentsIds.append(os.path.splitext(path)[0])

print(studentsIds)

def findEncodings(imgList):
    encodeList = []
    for img in imgList:
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        encode = face_recognition.face_encodings(img)[0]
        encodeList.append(encode)
    return encodeList

print("Encoding Started")
encodeListknown = findEncodings(imgList)
encodeListknownWithIds = [encodeListknown, studentsIds]
print("Encoding Complete")

file = open("EncodeFile.p", "wb")
pickle.dump(encodeListknownWithIds, file)
file.close()
print("File Saved")