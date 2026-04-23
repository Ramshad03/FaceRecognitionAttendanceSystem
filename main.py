import os
import pickle
import cv2
import cvzone
import face_recognition
import numpy as np
import json
from datetime import datetime

cap = cv2.VideoCapture(0)
cap.set(3, 640)
cap.set(4, 480)

imgBackground = cv2.imread('Resources/background.png')

# Load mode images
folderModePath = 'Resources/Modes'
modePathList = os.listdir(folderModePath)
imgModeList = []
for path in modePathList:
    imgModeList.append(cv2.imread(os.path.join(folderModePath, path)))

# Load encoding file
print("Loading Encode File...")
file = open('EncodeFile.p', 'rb')
encodeListknownWithIds = pickle.load(file)
file.close()
encodeListknown, studentsIds = encodeListknownWithIds
print("Encode File Loaded")

# Load student data from JSON (replaces Firebase)
with open('studentData.json', 'r') as f:
    studentData = json.load(f)

modeType = 0
counter = 0
id = -1
studentInfo = None
imgStudent = None

while True:
    success, img = cap.read()

    imgS = cv2.resize(img, (0, 0), None, 0.25, 0.25)
    imgS = cv2.cvtColor(imgS, cv2.COLOR_BGR2RGB)

    facecurFrame = face_recognition.face_locations(imgS)
    encodeCurFrame = face_recognition.face_encodings(imgS, facecurFrame)

    imgBackground[162:162 + 480, 55:55 + 640] = img
    imgBackground[44:44 + 633, 808:808 + 414] = imgModeList[modeType]

    if facecurFrame:

        for encodeFace, faceLoc in zip(encodeCurFrame, facecurFrame):
            matches = face_recognition.compare_faces(encodeListknown, encodeFace)
            faceDis = face_recognition.face_distance(encodeListknown, encodeFace)

            matchIndex = np.argmin(faceDis)

            if matches[matchIndex]:
                y1, x2, y2, x1 = faceLoc
                y1, x2, y2, x1 = y1 * 4, x2 * 4, y2 * 4, x1 * 4
                bbox = 55 + x1, 162 + y1, x2 - x1, y2 - y1
                imgBackground = cvzone.cornerRect(imgBackground, bbox, rt=0)
                id = studentsIds[matchIndex]

                if counter == 0:
                    #cvzone.putTextRect(imgBackground,'Loading',(275,400))
                    cv2.imshow("Face Attendace", imgBackground)
                    cv2.waitKey(1)
                    counter = 1
                    modeType = 1

        if counter != 0:
            if counter == 1:
                # Load from JSON (replaces Firebase db.reference get)
                studentInfo = studentData[id]
                print(studentInfo)

                # Load student image from local Images folder
                imgStudent = cv2.imread(f'Images/{id}.png')
                if imgStudent is None:
                    imgStudent = cv2.imread(f'Images/{id}.jpg')

                # Update time in attendance
                datetimeObject = datetime.strptime(studentInfo['last_attendance_time'], "%Y-%m-%d %H:%M:%S")
                secondsElapsed = (datetime.now() - datetimeObject).total_seconds()
                print(secondsElapsed)

                if secondsElapsed > 30:  # only update if 30 seconds have passed
                    studentData[id]['total_attendance'] += 1
                    studentData[id]['last_attendance_time'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    with open('studentData.json', 'w') as f:
                        json.dump(studentData, f, indent=4)

                else:
                    modeType =3
                    counter=0
                    imgBackground[44:44 + 633, 808:808 + 414] = imgModeList[modeType]

            if modeType != 3:



                if 10<counter<20:
                    modeType = 2
                imgBackground[44:44 + 633, 808:808 + 414] = imgModeList[modeType]



                if counter<=10:
                    cv2.putText(imgBackground, str(studentInfo['total_attendance']), (861, 125),
                                cv2.FONT_HERSHEY_COMPLEX, 1, (255, 255, 255), 1)
                    cv2.putText(imgBackground, str(studentInfo['major']), (1006, 493),
                                cv2.FONT_HERSHEY_COMPLEX, 0.5, (255, 255, 255), 1)
                    cv2.putText(imgBackground, str(id), (1006, 550),
                                cv2.FONT_HERSHEY_COMPLEX, 0.5, (255, 255, 255), 1)
                    cv2.putText(imgBackground, str(studentInfo['standing']), (910, 625),
                                cv2.FONT_HERSHEY_COMPLEX, 0.6, (100, 100, 100), 1)
                    cv2.putText(imgBackground, str(studentInfo['year']), (1025, 625),
                                cv2.FONT_HERSHEY_COMPLEX, 0.6, (100, 100, 100), 1)
                    cv2.putText(imgBackground, str(studentInfo['Starting_year']), (1125, 625),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (100, 100, 100), 1)


                    (w,h),_ = cv2.getTextSize(studentInfo['name'],cv2.FONT_HERSHEY_COMPLEX, 1, 1)
                    offset = (414-w)//2
                    cv2.putText(imgBackground, str(studentInfo['name']), (808+offset, 445),
                                cv2.FONT_HERSHEY_COMPLEX, 1, (50, 50, 50), 1)

                    # Display student image (replaces Firebase Storage download)
                    if imgStudent is not None:
                        imgStudent = cv2.resize(imgStudent, (216, 216))
                        imgBackground[175:175 + 216, 909:909 + 216] = imgStudent

                counter += 1

                if counter>=20:
                    counter = 0
                    modeType = 0
                    studentInfo=[]
                    imgStudent = []
                    imgBackground[44:44 + 633, 808:808 + 414] = imgModeList[modeType]
    else:
        modeType=0
        counter=0


    cv2.imshow("Face Attendace", imgBackground)
    cv2.waitKey(1)
