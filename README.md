  # Gaze Estimation Algorithm
  
  **Authors:** Carla Zou Yin Rodríguez-Rubio, Gemma Yebra-Berenguer, Selene Caro-Via, Alejandro González-Alzate
  
  **Last modified:** November 2025  
  **Contact:** carlazouyin@gmail.com  
  
  This project provides an implementation of a vision-based gaze estimation system related to the method presented in the paper cited below, titled [*What are you Looking at? A Preliminary Vision-Based Gaze Estimation Algorithm for Humanoid Robots in Educational Environments*](https://link.springer.com/chapter/10.1007/978-981-96-3525-2_18). The system predicts where a person is looking using images captured from a standard webcam, with the aim of exploring a low-cost, non-intrusive and accessible alternative to expensive traditional eye-tracking devices.
  
  The algorithm extracts head posture (yaw, pitch) and eye posture (iris-based descriptors) from facial landmarks and then applies a linear gaze estimation model to estimate the coordinates of the user's screen. As indicated in the study, combining head and eye posture descriptors can improve the precision and accuracy of gaze prediction compared to using head posture alone.
  
  ## 🧠 Abstract
  This paper presents a novel human gaze prediction algorithm based on computer vision and algebraic techniques. The proposed method measures the relative position of the iris within the eye in an image and, by integrating this information with an existing 3D head pose estimation model, estimates the gaze direction. Experiments are conducted in a controlled scenario where different points are displayed on a screen (with known screen coordinates), and participants are instructed to sequentially look at them using different approaches while images capturing their faces are taken. By extracting the head and eye pose descriptors from these images and combining them with the known screen coordinates, a gaze prediction model is trained. After the validation process, as a result, the introduction of the new eye pose descriptors in the model increases its accuracy and precision by 10 \% and 28 \%, respectively, making the system more robust. This research is part of the Spanish-funded project "DivInTech" and its future aim is to adapt the developed model for children with autism (ASD). Such model will subsequently be used in this project to evaluate the interaction between the study subjects (children with ASD) and the humanoid robot NAO during different educational activities.
  
  
  
  ## 🧱 Project Structure
  
  ### **Model**
  Contains the core computational logic of the system, including head and eye pose estimation and the proposed linear gaze prediction model. It also manages data processing tasks such as calibration, normalisation, and storing intermediate results.
  
  ### **View**
  Includes all graphical interface components used to display the camera feed, guide the user through calibration or testing, and visualise prediction outputs. It focuses solely on presentation and user interaction.
  
  ### **Controller**
  Handles the overall application flow, linking the Model and View. It manages webcam acquisition, coordinates the calibration and test procedures, and updates the interface with the results computed by the Model.
  
  ## 📦 Installation
  
  This project includes a `requirements.txt` file containing all necessary Python dependencies.
  
  To install them, run:
  
  ```bash
  pip install -r requirements.txt
  ```
  
  
  ## 🚀 Usage
  
  After installing all the dependencies, you can run the application using:
  
  ```bash
  python3 main.py
  ```
  
  ## 📄 Citation
  [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.17782870.svg)](https://doi.org/10.5281/zenodo.17782870)

  If you find this work useful in your research, please consider citing the following publication using the BibTeX entry below:
  
  ```bash
  @InProceedings{10.1007/978-981-96-3525-2_18,
  author="Rodr{\'i}guez-Rubio, Carla Zou Yin
  and Caro-Via, Selene
  and Yebra-Berenguer, Gemma
  and Gonz{\'a}lez Alzate, Alejandro",
  editor="Palinko, Oskar
  and Bodenhagen, Leon
  and Cabibihan, John-John
  and Fischer, Kerstin
  and {\v{S}}abanovi{\'{c}}, Selma
  and Winkle, Katie
  and Behera, Laxmidhar
  and Ge, Shuzhi Sam
  and Chrysostomou, Dimitrios
  and Jiang, Wanyue
  and He, Hongsheng",
  title="What are you Looking at?",
  booktitle="Social Robotics",
  year="2025",
  publisher="Springer Nature Singapore",
  address="Singapore",
  pages="211--224",
  abstract="This paper presents a novel human gaze prediction algorithm based on computer vision and algebraic techniques. The proposed method measures the relative position of the iris within the eye in an image and, by integrating this information with an existing 3D head pose estimation model, estimates the gaze direction. Experiments are conducted in a controlled scenario where different points are displayed on a screen (with known screen coordinates), and participants are instructed to sequentially look at them using different approaches while images capturing their faces are taken. By extracting the head and eye pose descriptors from these images and combining them with the known screen coordinates, a gaze prediction model is trained. After the validation process, as a result, the introduction of the new eye pose descriptors in the model increases its accuracy and precision by 10{\%} and 28{\%}, respectively, making the system more robust. This research is part of the Spanish-funded project ``DivInTech'' and its future aim is to adapt the developed model for children with autism (ASD). Such model will subsequently be used in this project to evaluate the interaction between the study subjects (children with ASD) and the humanoid robot NAO during different educational activities.",
  isbn="978-981-96-3525-2"
  }
  ```
  
  ## 📜 License
  This repository is distributed under the MIT License, allowing free use, modification, and distribution with attribution.
  
