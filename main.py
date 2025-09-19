import cv2
import mediapipe as mp

mp_pose = mp.solutions.pose
pose = mp_pose.Pose()
mp_drawing = mp.solutions.drawing_utils

cap = cv2.VideoCapture("back.mp4")

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = pose.process(frame_rgb)

    if results.pose_landmarks:
        # Draw landmarks on the frame
        mp_drawing.draw_landmarks(frame, results.pose_landmarks, mp_pose.POSE_CONNECTIONS)

        # Build dictionary of joint positions
        landmarks = results.pose_landmarks.landmark
        joints_dict = {}
        for i, lm in enumerate(landmarks):
            joint_name = mp_pose.PoseLandmark(i).name  # e.g. 'LEFT_ELBOW'
            joints_dict[joint_name] = {
                "x": lm.x,
                "y": lm.y,
                "z": lm.z,
                "visibility": lm.visibility
            }

        print(joints_dict)  # print per frame

    cv2.imshow("Pose Estimation", frame)
    if cv2.waitKey(10) & 0xFF == 27:  # press Esc to quit
        break

cap.release()
cv2.destroyAllWindows()
