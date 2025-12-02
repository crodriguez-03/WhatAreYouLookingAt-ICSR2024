"""-----------------------------------------------------------------------------------------------------------------------------------
GazePredictor.py
-----------------------------------------------------------------------------------------------------------------------------------"""

'''+++++++++++++
External imports
+++++++++++++'''
import cv2
import mediapipe as mp
import numpy as np


class GazePredictor:
    LEFT_EYE = [362, 382, 381, 380, 374, 373, 390, 249, 263, 466, 388, 387, 386, 385, 384, 398]
    LEFT_IRIS = [474, 475, 476, 477]
    RIGHT_EYE = [33, 7, 163, 144, 145, 153, 154, 155, 133, 173, 157, 158, 159, 160, 161, 246]
    RIGHT_IRIS = [469, 470, 471, 472]

    def drawFaceMesh(self, image):
        with mp.solutions.face_mesh.FaceMesh(max_num_faces=1, refine_landmarks=True, min_detection_confidence=0.5,
                                             min_tracking_confidence=0.5) as face_mesh:
            image = cv2.cvtColor(cv2.flip(image, 1), cv2.COLOR_BGR2RGB)
            image.flags.writeable = False
            results = face_mesh.process(image)
            image.flags.writeable = True
            image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

            if results.multi_face_landmarks:
                mp_drawing = mp.solutions.drawing_utils
                drawing_spec = mp_drawing.DrawingSpec(thickness=1, circle_radius=1)

                mp_drawing.draw_landmarks(
                    image=image,
                    landmark_list=results.multi_face_landmarks[0],
                    connections=mp.solutions.face_mesh.FACEMESH_CONTOURS,
                    landmark_drawing_spec=drawing_spec,
                    connection_drawing_spec=drawing_spec)

        return image

    def _processFrame(self, image):
        with mp.solutions.face_mesh.FaceMesh(max_num_faces=1, refine_landmarks=True, min_detection_confidence=0.5,
                                             min_tracking_confidence=0.5) as face_mesh:
            image = cv2.cvtColor(cv2.flip(image, 1), cv2.COLOR_BGR2RGB)
            image.flags.writeable = False
            results = face_mesh.process(image)
            image.flags.writeable = True
            image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

        return image, results

    def _findPosition(self, results, img_w, img_h):
        return np.array([np.multiply([p.x, p.y], [img_w, img_h]).astype(int) for p in results])

    def _calculateEyeParameter(self, point1, point2, center_eye, image):
        cv2.line(image, tuple(center_eye), tuple(point1), (255, 0, 0), 2)

        v = np.abs(point1 - point2)
        u = np.abs(center_eye - point1)
        c = np.dot(u, v) / np.dot(v, v)
        return c

    def getEyesParametersFromFrame(self, image):
        image, results = self._processFrame(image)
        img_h, img_w, _ = image.shape

        if results.multi_face_landmarks:
            img_h, img_w, _ = image.shape
            mesh_points = self._findPosition(results.multi_face_landmarks[0].landmark, img_w, img_h)

            (l_cx, l_cy), l_radius = cv2.minEnclosingCircle(mesh_points[self.LEFT_IRIS])
            (r_cx, r_cy), r_radius = cv2.minEnclosingCircle(mesh_points[self.RIGHT_IRIS])
            center_left = np.array([l_cx, l_cy], dtype=np.int32)
            center_right = np.array([r_cx, r_cy], dtype=np.int32)

            alpha = self._calculateEyeParameter(mesh_points[self.RIGHT_EYE][0], mesh_points[self.RIGHT_EYE][8],
                                                center_right, image)
            beta = self._calculateEyeParameter(mesh_points[self.RIGHT_EYE][4], mesh_points[self.RIGHT_EYE][12],
                                               center_right, image)
        else:
            alpha = 0
            beta = 0
        return alpha, beta

    def getFaceCoordinates(self, faceLandmarks, img_w, img_h):
        face_3d = np.empty([], dtype=np.float64)
        face_2d = np.empty([], dtype=np.float64)

        for i, landmark in enumerate(faceLandmarks):
            if i == 33 or i == 263 or i == 1 or i == 61 or i == 291 or i == 199:
                x, y = int(landmark.x * img_w), int(landmark.y * img_h)
                face_2d = np.append(face_2d, [x, y])
                face_3d = np.append(face_3d, [x, y, landmark.z])

        return face_2d, face_3d

    def getHeadParametersFromFrame(self, image):
        image, results = self._processFrame(image)
        img_h, img_w, _ = image.shape

        if results.multi_face_landmarks:
            face_3d = []
            face_2d = []

            for i, landmark in enumerate(results.multi_face_landmarks[0].landmark):
                if i == 33 or i == 263 or i == 1 or i == 61 or i == 291 or i == 199:
                    x, y = int(landmark.x * img_w), int(landmark.y * img_h)

                    # Get the 2D and 3D coordinates
                    face_2d.append([x, y])
                    face_3d.append([x, y, landmark.z])

            face_2d = np.array(face_2d, dtype=np.float64)
            face_3d = np.array(face_3d, dtype=np.float64)

            # Camera internals
            focal_length = 1 * img_w
            cam_matrix = np.array([[focal_length, 0, img_h / 2], [0, focal_length, img_w / 2], [0, 0, 1]])
            dist_matrix = np.zeros((4, 1), dtype=np.float64)

            # Solve PnP
            # TODO: Decidir que fer amb el success
            success, rotationalVector, _ = cv2.solvePnP(face_3d, face_2d, cam_matrix, dist_matrix)

            # Get rotational matrix
            rotationalMatrix, _ = cv2.Rodrigues(rotationalVector)

            # Get angles
            angles, _, _, _, _, _ = cv2.RQDecomp3x3(rotationalMatrix)

            # Get the y rotation degree
            x = angles[0] * 100
            y = angles[1] * 100
        else:
            x = 0
            y = 0
        return x, y
