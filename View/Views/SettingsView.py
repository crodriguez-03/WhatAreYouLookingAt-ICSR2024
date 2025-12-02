"""-----------------------------------------------------------------------------------------------------------------------------------
SettingsView.py
-----------------------------------------------------------------------------------------------------------------------------------"""

from PyQt6 import QtCore, QtGui, QtWidgets


class SettingsView(object):
    def setupUi(self, Dialog):
        Dialog.setObjectName("Dialog")
        Dialog.setWindowModality(QtCore.Qt.WindowModality.ApplicationModal)
        Dialog.resize(540, 623)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.MinimumExpanding,
                                           QtWidgets.QSizePolicy.Policy.MinimumExpanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(Dialog.sizePolicy().hasHeightForWidth())
        Dialog.setSizePolicy(sizePolicy)
        Dialog.setMouseTracking(False)
        icon = QtGui.QIcon()
        icon.addPixmap(QtGui.QPixmap(
            "View/Views/Media/config.png"),
                       QtGui.QIcon.Mode.Normal, QtGui.QIcon.State.Off)
        Dialog.setWindowIcon(icon)
        Dialog.setToolTip("")
        Dialog.setAutoFillBackground(False)
        Dialog.setStyleSheet("background: white")
        Dialog.setSizeGripEnabled(True)
        Dialog.setModal(True)
        self.horizontalLayout = QtWidgets.QHBoxLayout(Dialog)
        self.horizontalLayout.setObjectName("horizontalLayout")
        self.gridLayout = QtWidgets.QGridLayout()
        self.gridLayout.setObjectName("gridLayout")
        self.distanceToScreenComboBox = QtWidgets.QComboBox(parent=Dialog)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.Expanding,
                                           QtWidgets.QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.distanceToScreenComboBox.sizePolicy().hasHeightForWidth())
        self.distanceToScreenComboBox.setSizePolicy(sizePolicy)
        self.distanceToScreenComboBox.setMinimumSize(QtCore.QSize(225, 0))
        self.distanceToScreenComboBox.setMaximumSize(QtCore.QSize(16777215, 24))
        self.distanceToScreenComboBox.setFocusPolicy(QtCore.Qt.FocusPolicy.WheelFocus)
        self.distanceToScreenComboBox.setAutoFillBackground(False)
        self.distanceToScreenComboBox.setStyleSheet("QComboBox {\n"
                                                    "    height: 20px;\n"
                                                    "    font-size: 16px;\n"
                                                    "    border: 1px solid black;\n"
                                                    "    border-radius: 3px;\n"
                                                    "    padding: 1px 18px 1px 3px;\n"
                                                    "    background: qlineargradient(x1: 0, y1: 0, x2: 0, y2: 1,\n"
                                                    "                                 stop: 0 #E1E1E1, stop: 0.4 #DDDDDD,\n"
                                                    "                                 stop: 0.5 #D8D8D8, stop: 1.0 #D3D3D3);\n"
                                                    "}\n"
                                                    "\n"
                                                    "QComboBox:focus {\n"
                                                    "    border: 2px solid black;\n"
                                                    "}\n"
                                                    "\n"
                                                    "QComboBox:!editable, QComboBox::drop-down:editable {\n"
                                                    "     background: qlineargradient(x1: 0, y1: 0, x2: 0, y2: 1,\n"
                                                    "                                 stop: 0 #E1E1E1, stop: 0.4 #DDDDDD,\n"
                                                    "                                 stop: 0.5 #D8D8D8, stop: 1.0 #D3D3D3);\n"
                                                    "}\n"
                                                    "\n"
                                                    "QComboBox::drop-down {\n"
                                                    "    border-top-right-radius: 3px; \n"
                                                    "    border-bottom-right-radius: 3px;\n"
                                                    "}\n"
                                                    "\n"
                                                    "QComboBox QAbstractItemView {\n"
                                                    "    border: 1px solid black;    \n"
                                                    "    background: white;\n"
                                                    "    selection-background-color: #0096ff;\n"
                                                    "}\n"
                                                    "\n"
                                                    "QComboBox::down-arrow {\n"
                                                    "    image: url(View/Views/Media/arrow.png);\n"
                                                    "    height: 16px; \n"
                                                    "}")
        self.distanceToScreenComboBox.setLocale(
            QtCore.QLocale(QtCore.QLocale.Language.English, QtCore.QLocale.Country.UnitedKingdom))
        self.distanceToScreenComboBox.setInputMethodHints(QtCore.Qt.InputMethodHint.ImhDigitsOnly)
        self.distanceToScreenComboBox.setEditable(True)
        self.distanceToScreenComboBox.setCurrentText("")
        self.distanceToScreenComboBox.setSizeAdjustPolicy(QtWidgets.QComboBox.SizeAdjustPolicy.AdjustToContents)
        self.distanceToScreenComboBox.setObjectName("distanceToScreenComboBox")
        self.gridLayout.addWidget(self.distanceToScreenComboBox, 9, 2, 1, 1)
        self.screenLabel = QtWidgets.QLabel(parent=Dialog)
        self.screenLabel.setStyleSheet("font-size:16pt; color:black")
        self.screenLabel.setLocale(
            QtCore.QLocale(QtCore.QLocale.Language.English, QtCore.QLocale.Country.UnitedKingdom))
        self.screenLabel.setObjectName("screenLabel")
        self.gridLayout.addWidget(self.screenLabel, 10, 1, 1, 1)
        self.numTestPointsComboBox = QtWidgets.QComboBox(parent=Dialog)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.Expanding,
                                           QtWidgets.QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.numTestPointsComboBox.sizePolicy().hasHeightForWidth())
        self.numTestPointsComboBox.setSizePolicy(sizePolicy)
        self.numTestPointsComboBox.setMinimumSize(QtCore.QSize(225, 0))
        self.numTestPointsComboBox.setMaximumSize(QtCore.QSize(16777215, 24))
        self.numTestPointsComboBox.setFocusPolicy(QtCore.Qt.FocusPolicy.WheelFocus)
        self.numTestPointsComboBox.setAutoFillBackground(False)
        self.numTestPointsComboBox.setStyleSheet("QComboBox {\n"
                                                 "    height: 20px;\n"
                                                 "    font-size: 16px;\n"
                                                 "    border: 1px solid black;\n"
                                                 "    border-radius: 3px;\n"
                                                 "    padding: 1px 18px 1px 3px;\n"
                                                 "    background: qlineargradient(x1: 0, y1: 0, x2: 0, y2: 1,\n"
                                                 "                                 stop: 0 #E1E1E1, stop: 0.4 #DDDDDD,\n"
                                                 "                                 stop: 0.5 #D8D8D8, stop: 1.0 #D3D3D3);\n"
                                                 "}\n"
                                                 "\n"
                                                 "QComboBox:focus {\n"
                                                 "    border: 2px solid black;\n"
                                                 "}\n"
                                                 "\n"
                                                 "QComboBox:!editable, QComboBox::drop-down:editable {\n"
                                                 "     background: qlineargradient(x1: 0, y1: 0, x2: 0, y2: 1,\n"
                                                 "                                 stop: 0 #E1E1E1, stop: 0.4 #DDDDDD,\n"
                                                 "                                 stop: 0.5 #D8D8D8, stop: 1.0 #D3D3D3);\n"
                                                 "}\n"
                                                 "\n"
                                                 "QComboBox::drop-down {\n"
                                                 "    border-top-right-radius: 3px; \n"
                                                 "    border-bottom-right-radius: 3px;\n"
                                                 "}\n"
                                                 "\n"
                                                 "QComboBox QAbstractItemView {\n"
                                                 "    border: 1px solid black;    \n"
                                                 "    background: white;\n"
                                                 "    selection-background-color: #0096ff;\n"
                                                 "}\n"
                                                 "\n"
                                                 "QComboBox::down-arrow {\n"
                                                 "    image: url(View/Views/Media/arrow.png);\n"
                                                 "    height: 16px; \n"
                                                 "}")
        self.numTestPointsComboBox.setLocale(
            QtCore.QLocale(QtCore.QLocale.Language.English, QtCore.QLocale.Country.UnitedKingdom))
        self.numTestPointsComboBox.setEditable(True)
        self.numTestPointsComboBox.setSizeAdjustPolicy(QtWidgets.QComboBox.SizeAdjustPolicy.AdjustToContents)
        self.numTestPointsComboBox.setObjectName("numTestPointsComboBox")
        self.numTestPointsComboBox.addItem("")
        self.numTestPointsComboBox.addItem("")
        self.gridLayout.addWidget(self.numTestPointsComboBox, 5, 2, 1, 1)
        self.numCalibrationPointsLabel = QtWidgets.QLabel(parent=Dialog)
        self.numCalibrationPointsLabel.setStyleSheet("font-size:16pt; color:black")
        self.numCalibrationPointsLabel.setLocale(
            QtCore.QLocale(QtCore.QLocale.Language.English, QtCore.QLocale.Country.UnitedKingdom))
        self.numCalibrationPointsLabel.setObjectName("numCalibrationPointsLabel")
        self.gridLayout.addWidget(self.numCalibrationPointsLabel, 4, 1, 1, 1)
        self.numTestPointsLabel = QtWidgets.QLabel(parent=Dialog)
        self.numTestPointsLabel.setStyleSheet("font-size:16pt; color:black")
        self.numTestPointsLabel.setLocale(
            QtCore.QLocale(QtCore.QLocale.Language.English, QtCore.QLocale.Country.UnitedKingdom))
        self.numTestPointsLabel.setObjectName("numTestPointsLabel")
        self.gridLayout.addWidget(self.numTestPointsLabel, 5, 1, 1, 1)
        self.title = QtWidgets.QLabel(parent=Dialog)
        self.title.setStyleSheet("font-size:36pt; font-weight:700; color:#0096ff")
        self.title.setLocale(QtCore.QLocale(QtCore.QLocale.Language.English, QtCore.QLocale.Country.UnitedKingdom))
        self.title.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.title.setObjectName("title")
        self.gridLayout.addWidget(self.title, 1, 1, 1, 2)
        self.numSamplesPerPointComboBox = QtWidgets.QSpinBox(parent=Dialog)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.Expanding,
                                           QtWidgets.QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.numSamplesPerPointComboBox.sizePolicy().hasHeightForWidth())
        self.numSamplesPerPointComboBox.setSizePolicy(sizePolicy)
        self.numSamplesPerPointComboBox.setMaximumSize(QtCore.QSize(16777215, 24))
        self.numSamplesPerPointComboBox.setStyleSheet("height: 20px; font-size: 16px;")
        self.numSamplesPerPointComboBox.setLocale(
            QtCore.QLocale(QtCore.QLocale.Language.English, QtCore.QLocale.Country.UnitedKingdom))
        self.numSamplesPerPointComboBox.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.numSamplesPerPointComboBox.setMinimum(1)
        self.numSamplesPerPointComboBox.setMaximum(16777215)
        self.numSamplesPerPointComboBox.setObjectName("numSamplesPerPointComboBox")
        self.gridLayout.addWidget(self.numSamplesPerPointComboBox, 6, 2, 1, 1)
        spacerItem = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Policy.Minimum,
                                           QtWidgets.QSizePolicy.Policy.Minimum)
        self.gridLayout.addItem(spacerItem, 7, 0, 1, 1)
        spacerItem1 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Policy.Minimum,
                                            QtWidgets.QSizePolicy.Policy.Minimum)
        self.gridLayout.addItem(spacerItem1, 7, 3, 1, 1)
        self.numCalibrationRoundsComboBox = QtWidgets.QSpinBox(parent=Dialog)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.Expanding,
                                           QtWidgets.QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.numCalibrationRoundsComboBox.sizePolicy().hasHeightForWidth())
        self.numCalibrationRoundsComboBox.setSizePolicy(sizePolicy)
        self.numCalibrationRoundsComboBox.setMaximumSize(QtCore.QSize(16777215, 24))
        self.numCalibrationRoundsComboBox.setStyleSheet("height: 20px; font-size: 16px;")
        self.numCalibrationRoundsComboBox.setLocale(
            QtCore.QLocale(QtCore.QLocale.Language.English, QtCore.QLocale.Country.UnitedKingdom))
        self.numCalibrationRoundsComboBox.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.numCalibrationRoundsComboBox.setMinimum(1)
        self.numCalibrationRoundsComboBox.setMaximum(16777215)
        self.numCalibrationRoundsComboBox.setObjectName("numCalibrationRoundsComboBox")
        self.gridLayout.addWidget(self.numCalibrationRoundsComboBox, 7, 2, 1, 1)
        self.cameraLabel = QtWidgets.QLabel(parent=Dialog)
        self.cameraLabel.setStyleSheet("font-size:16pt; color:black")
        self.cameraLabel.setLocale(
            QtCore.QLocale(QtCore.QLocale.Language.English, QtCore.QLocale.Country.UnitedKingdom))
        self.cameraLabel.setObjectName("cameraLabel")
        self.gridLayout.addWidget(self.cameraLabel, 11, 1, 1, 1)
        spacerItem2 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Policy.Minimum,
                                            QtWidgets.QSizePolicy.Policy.Minimum)
        self.gridLayout.addItem(spacerItem2, 13, 1, 1, 1)
        spacerItem3 = QtWidgets.QSpacerItem(20, 60, QtWidgets.QSizePolicy.Policy.Minimum,
                                            QtWidgets.QSizePolicy.Policy.MinimumExpanding)
        self.gridLayout.addItem(spacerItem3, 14, 1, 1, 1)
        spacerItem4 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Policy.Minimum,
                                            QtWidgets.QSizePolicy.Policy.Minimum)
        self.gridLayout.addItem(spacerItem4, 2, 1, 1, 1)
        spacerItem5 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Policy.Minimum,
                                            QtWidgets.QSizePolicy.Policy.Minimum)
        self.gridLayout.addItem(spacerItem5, 0, 1, 1, 1)
        self.nameLabel = QtWidgets.QLabel(parent=Dialog)
        self.nameLabel.setStyleSheet("font-size:16pt; color:black")
        self.nameLabel.setLocale(QtCore.QLocale(QtCore.QLocale.Language.English, QtCore.QLocale.Country.UnitedKingdom))
        self.nameLabel.setObjectName("nameLabel")
        self.gridLayout.addWidget(self.nameLabel, 3, 1, 1, 1)
        self.numTestRoundsLabel = QtWidgets.QLabel(parent=Dialog)
        self.numTestRoundsLabel.setStyleSheet("font-size:16pt; color:black")
        self.numTestRoundsLabel.setLocale(
            QtCore.QLocale(QtCore.QLocale.Language.English, QtCore.QLocale.Country.UnitedKingdom))
        self.numTestRoundsLabel.setObjectName("numTestRoundsLabel")
        self.gridLayout.addWidget(self.numTestRoundsLabel, 8, 1, 1, 1)
        self.numCalibrationPointsComboBox = QtWidgets.QComboBox(parent=Dialog)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.Expanding,
                                           QtWidgets.QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.numCalibrationPointsComboBox.sizePolicy().hasHeightForWidth())
        self.numCalibrationPointsComboBox.setSizePolicy(sizePolicy)
        self.numCalibrationPointsComboBox.setMinimumSize(QtCore.QSize(225, 0))
        self.numCalibrationPointsComboBox.setMaximumSize(QtCore.QSize(16777215, 24))
        self.numCalibrationPointsComboBox.setFocusPolicy(QtCore.Qt.FocusPolicy.WheelFocus)
        self.numCalibrationPointsComboBox.setAutoFillBackground(False)
        self.numCalibrationPointsComboBox.setStyleSheet("QComboBox {\n"
                                                        "    height: 20px;\n"
                                                        "    font-size: 16px;\n"
                                                        "    border: 1px solid black;\n"
                                                        "    border-radius: 3px;\n"
                                                        "    padding: 1px 18px 1px 3px;\n"
                                                        "    background: qlineargradient(x1: 0, y1: 0, x2: 0, y2: 1,\n"
                                                        "                                 stop: 0 #E1E1E1, stop: 0.4 #DDDDDD,\n"
                                                        "                                 stop: 0.5 #D8D8D8, stop: 1.0 #D3D3D3);\n"
                                                        "}\n"
                                                        "\n"
                                                        "QComboBox:focus {\n"
                                                        "    border: 2px solid black;\n"
                                                        "}\n"
                                                        "\n"
                                                        "QComboBox:!editable, QComboBox::drop-down:editable {\n"
                                                        "     background: qlineargradient(x1: 0, y1: 0, x2: 0, y2: 1,\n"
                                                        "                                 stop: 0 #E1E1E1, stop: 0.4 #DDDDDD,\n"
                                                        "                                 stop: 0.5 #D8D8D8, stop: 1.0 #D3D3D3);\n"
                                                        "}\n"
                                                        "\n"
                                                        "QComboBox::drop-down {\n"
                                                        "    border-top-right-radius: 3px; \n"
                                                        "    border-bottom-right-radius: 3px;\n"
                                                        "}\n"
                                                        "\n"
                                                        "QComboBox QAbstractItemView {\n"
                                                        "    border: 1px solid black;    \n"
                                                        "    background: white;\n"
                                                        "    selection-background-color: #0096ff;\n"
                                                        "}\n"
                                                        "\n"
                                                        "QComboBox::down-arrow {\n"
                                                        "    image: url(View/Views/Media/arrow.png);\n"
                                                        "    height: 16px; \n"
                                                        "}")
        self.numCalibrationPointsComboBox.setLocale(
            QtCore.QLocale(QtCore.QLocale.Language.English, QtCore.QLocale.Country.UnitedKingdom))
        self.numCalibrationPointsComboBox.setInputMethodHints(QtCore.Qt.InputMethodHint.ImhDigitsOnly)
        self.numCalibrationPointsComboBox.setEditable(True)
        self.numCalibrationPointsComboBox.setSizeAdjustPolicy(QtWidgets.QComboBox.SizeAdjustPolicy.AdjustToContents)
        self.numCalibrationPointsComboBox.setObjectName("numCalibrationPointsComboBox")
        self.numCalibrationPointsComboBox.addItem("")
        self.numCalibrationPointsComboBox.addItem("")
        self.gridLayout.addWidget(self.numCalibrationPointsComboBox, 4, 2, 1, 1)
        self.dialogButtonBox = QtWidgets.QHBoxLayout()
        self.dialogButtonBox.setObjectName("dialogButtonBox")
        self.cancelButton = QtWidgets.QPushButton(parent=Dialog)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.Expanding,
                                           QtWidgets.QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.cancelButton.sizePolicy().hasHeightForWidth())
        self.cancelButton.setSizePolicy(sizePolicy)
        self.cancelButton.setMaximumSize(QtCore.QSize(80, 40))
        font = QtGui.QFont()
        font.setPointSize(1)
        font.setBold(False)
        font.setKerning(True)
        self.cancelButton.setFont(font)
        self.cancelButton.setFocusPolicy(QtCore.Qt.FocusPolicy.NoFocus)
        self.cancelButton.setAutoFillBackground(False)
        self.cancelButton.setStyleSheet(
            "QPushButton { background-color: white; border: 1px solid black; border-radius: 5px; color: black; font-size: 16px; font-weight: normal;}\n"
            "\n"
            "QPushButton:focus { border: 2px solid black; }\n"
            "\n"
            "QPushButton:pressed { background-color: black; color: white }\n"
            "")
        self.cancelButton.setLocale(
            QtCore.QLocale(QtCore.QLocale.Language.English, QtCore.QLocale.Country.UnitedKingdom))
        self.cancelButton.setCheckable(False)
        self.cancelButton.setChecked(False)
        self.cancelButton.setDefault(False)
        self.cancelButton.setFlat(False)
        self.cancelButton.setObjectName("cancelButton")
        self.dialogButtonBox.addWidget(self.cancelButton)
        spacerItem6 = QtWidgets.QSpacerItem(20, 5, QtWidgets.QSizePolicy.Policy.Fixed,
                                            QtWidgets.QSizePolicy.Policy.Minimum)
        self.dialogButtonBox.addItem(spacerItem6)
        self.saveButton = QtWidgets.QPushButton(parent=Dialog)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.Expanding,
                                           QtWidgets.QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.saveButton.sizePolicy().hasHeightForWidth())
        self.saveButton.setSizePolicy(sizePolicy)
        self.saveButton.setMaximumSize(QtCore.QSize(80, 40))
        font = QtGui.QFont()
        font.setPointSize(1)
        font.setBold(False)
        font.setKerning(False)
        self.saveButton.setFont(font)
        self.saveButton.setFocusPolicy(QtCore.Qt.FocusPolicy.NoFocus)
        self.saveButton.setAutoFillBackground(False)
        self.saveButton.setStyleSheet(
            "QPushButton { background-color: #0096FF; border: 1px solid black; border-radius: 5px; color: white; font-size: 16px; font-weight: normal;} QPushButton:focus { border: 2px solid black; } QPushButton:pressed { background-color: #76D6FF; }\n"
            "")
        self.saveButton.setLocale(QtCore.QLocale(QtCore.QLocale.Language.English, QtCore.QLocale.Country.UnitedKingdom))
        self.saveButton.setCheckable(False)
        self.saveButton.setObjectName("saveButton")
        self.dialogButtonBox.addWidget(self.saveButton)
        self.gridLayout.addLayout(self.dialogButtonBox, 14, 2, 1, 1)
        self.nameComboBox = QtWidgets.QComboBox(parent=Dialog)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.Expanding,
                                           QtWidgets.QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.nameComboBox.sizePolicy().hasHeightForWidth())
        self.nameComboBox.setSizePolicy(sizePolicy)
        self.nameComboBox.setMinimumSize(QtCore.QSize(225, 0))
        self.nameComboBox.setMaximumSize(QtCore.QSize(16777215, 24))
        self.nameComboBox.setFocusPolicy(QtCore.Qt.FocusPolicy.WheelFocus)
        self.nameComboBox.setAcceptDrops(False)
        self.nameComboBox.setToolTip("")
        self.nameComboBox.setStatusTip("")
        self.nameComboBox.setAutoFillBackground(False)
        self.nameComboBox.setStyleSheet("QComboBox {\n"
                                        "    height: 20px;\n"
                                        "    font-size: 16px;\n"
                                        "    border: 1px solid black;\n"
                                        "    border-radius: 3px;\n"
                                        "    padding: 1px 18px 1px 3px;\n"
                                        "    background: qlineargradient(x1: 0, y1: 0, x2: 0, y2: 1,\n"
                                        "                                 stop: 0 #E1E1E1, stop: 0.4 #DDDDDD,\n"
                                        "                                 stop: 0.5 #D8D8D8, stop: 1.0 #D3D3D3);\n"
                                        "}\n"
                                        "\n"
                                        "QComboBox:focus {\n"
                                        "    border: 2px solid black;\n"
                                        "}\n"
                                        "\n"
                                        "QComboBox:!editable, QComboBox::drop-down:editable {\n"
                                        "     background: qlineargradient(x1: 0, y1: 0, x2: 0, y2: 1,\n"
                                        "                                 stop: 0 #E1E1E1, stop: 0.4 #DDDDDD,\n"
                                        "                                 stop: 0.5 #D8D8D8, stop: 1.0 #D3D3D3);\n"
                                        "}\n"
                                        "\n"
                                        "QComboBox::drop-down {\n"
                                        "    border-top-right-radius: 3px; \n"
                                        "    border-bottom-right-radius: 3px;\n"
                                        "}\n"
                                        "\n"
                                        "QComboBox QAbstractItemView {\n"
                                        "    border: 1px solid black;    \n"
                                        "    background: white;\n"
                                        "    selection-background-color: #0096ff;\n"
                                        "}\n"
                                        "\n"
                                        "QComboBox::down-arrow {\n"
                                        "    image: url(View/Views/Media/arrow.png);\n"
                                        "    height: 16px; \n"
                                        "}")
        self.nameComboBox.setLocale(
            QtCore.QLocale(QtCore.QLocale.Language.English, QtCore.QLocale.Country.UnitedKingdom))
        self.nameComboBox.setEditable(True)
        self.nameComboBox.setMaxVisibleItems(10)
        self.nameComboBox.setSizeAdjustPolicy(QtWidgets.QComboBox.SizeAdjustPolicy.AdjustToContents)
        self.nameComboBox.setPlaceholderText("")
        self.nameComboBox.setDuplicatesEnabled(False)
        self.nameComboBox.setFrame(True)
        self.nameComboBox.setObjectName("nameComboBox")
        self.nameComboBox.addItem("")
        self.nameComboBox.addItem("")
        self.nameComboBox.addItem("")
        self.gridLayout.addWidget(self.nameComboBox, 3, 2, 1, 1)
        self.numCalibrationRoundsLabel = QtWidgets.QLabel(parent=Dialog)
        self.numCalibrationRoundsLabel.setStyleSheet("font-size:16pt; color:black")
        self.numCalibrationRoundsLabel.setLocale(
            QtCore.QLocale(QtCore.QLocale.Language.English, QtCore.QLocale.Country.UnitedKingdom))
        self.numCalibrationRoundsLabel.setObjectName("numCalibrationRoundsLabel")
        self.gridLayout.addWidget(self.numCalibrationRoundsLabel, 7, 1, 1, 1)
        self.screenComboBox = QtWidgets.QComboBox(parent=Dialog)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.Expanding,
                                           QtWidgets.QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.screenComboBox.sizePolicy().hasHeightForWidth())
        self.screenComboBox.setSizePolicy(sizePolicy)
        self.screenComboBox.setMinimumSize(QtCore.QSize(225, 0))
        self.screenComboBox.setMaximumSize(QtCore.QSize(16777215, 24))
        self.screenComboBox.setFocusPolicy(QtCore.Qt.FocusPolicy.WheelFocus)
        self.screenComboBox.setAutoFillBackground(False)
        self.screenComboBox.setStyleSheet("QComboBox {\n"
                                          "    height: 20px;\n"
                                          "    font-size: 16px;\n"
                                          "    border: 1px solid black;\n"
                                          "    border-radius: 3px;\n"
                                          "    padding: 1px 18px 1px 3px;\n"
                                          "    background: qlineargradient(x1: 0, y1: 0, x2: 0, y2: 1,\n"
                                          "                                 stop: 0 #E1E1E1, stop: 0.4 #DDDDDD,\n"
                                          "                                 stop: 0.5 #D8D8D8, stop: 1.0 #D3D3D3);\n"
                                          "}\n"
                                          "\n"
                                          "QComboBox:focus {\n"
                                          "    border: 2px solid black;\n"
                                          "}\n"
                                          "\n"
                                          "QComboBox:!editable, QComboBox::drop-down:editable {\n"
                                          "     background: qlineargradient(x1: 0, y1: 0, x2: 0, y2: 1,\n"
                                          "                                 stop: 0 #E1E1E1, stop: 0.4 #DDDDDD,\n"
                                          "                                 stop: 0.5 #D8D8D8, stop: 1.0 #D3D3D3);\n"
                                          "}\n"
                                          "\n"
                                          "QComboBox::drop-down {\n"
                                          "    border-top-right-radius: 3px; \n"
                                          "    border-bottom-right-radius: 3px;\n"
                                          "}\n"
                                          "\n"
                                          "QComboBox QAbstractItemView {\n"
                                          "    border: 1px solid black;    \n"
                                          "    background: white;\n"
                                          "    selection-background-color: #0096ff;\n"
                                          "}\n"
                                          "\n"
                                          "QComboBox::down-arrow {\n"
                                          "    image: url(View/Views/Media/arrow.png);\n"
                                          "    height: 16px; \n"
                                          "}")
        self.screenComboBox.setLocale(
            QtCore.QLocale(QtCore.QLocale.Language.English, QtCore.QLocale.Country.UnitedKingdom))
        self.screenComboBox.setEditable(True)
        self.screenComboBox.setSizeAdjustPolicy(QtWidgets.QComboBox.SizeAdjustPolicy.AdjustToContents)
        self.screenComboBox.setObjectName("screenComboBox")
        self.screenComboBox.addItem("")
        self.screenComboBox.addItem("")
        self.gridLayout.addWidget(self.screenComboBox, 10, 2, 1, 1)
        self.numSamplesPerPointLabel = QtWidgets.QLabel(parent=Dialog)
        self.numSamplesPerPointLabel.setStyleSheet("font-size:16pt; color:black")
        self.numSamplesPerPointLabel.setLocale(
            QtCore.QLocale(QtCore.QLocale.Language.English, QtCore.QLocale.Country.UnitedKingdom))
        self.numSamplesPerPointLabel.setObjectName("numSamplesPerPointLabel")
        self.gridLayout.addWidget(self.numSamplesPerPointLabel, 6, 1, 1, 1)
        self.numTestRoundsComboBox = QtWidgets.QSpinBox(parent=Dialog)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.Expanding,
                                           QtWidgets.QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.numTestRoundsComboBox.sizePolicy().hasHeightForWidth())
        self.numTestRoundsComboBox.setSizePolicy(sizePolicy)
        self.numTestRoundsComboBox.setMaximumSize(QtCore.QSize(16777215, 24))
        self.numTestRoundsComboBox.setStyleSheet("height: 20px; font-size: 16px;")
        self.numTestRoundsComboBox.setLocale(
            QtCore.QLocale(QtCore.QLocale.Language.English, QtCore.QLocale.Country.UnitedKingdom))
        self.numTestRoundsComboBox.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.numTestRoundsComboBox.setMinimum(1)
        self.numTestRoundsComboBox.setMaximum(16777215)
        self.numTestRoundsComboBox.setObjectName("numTestRoundsComboBox")
        self.gridLayout.addWidget(self.numTestRoundsComboBox, 8, 2, 1, 1)
        self.distanceToScreenLabel = QtWidgets.QLabel(parent=Dialog)
        font = QtGui.QFont()
        font.setPointSize(16)
        font.setKerning(True)
        self.distanceToScreenLabel.setFont(font)
        self.distanceToScreenLabel.setStyleSheet("font-size:16pt; color:black")
        self.distanceToScreenLabel.setLocale(
            QtCore.QLocale(QtCore.QLocale.Language.English, QtCore.QLocale.Country.UnitedKingdom))
        self.distanceToScreenLabel.setObjectName("distanceToScreenLabel")
        self.gridLayout.addWidget(self.distanceToScreenLabel, 9, 1, 1, 1)
        self.predictionMethodLabel = QtWidgets.QLabel(parent=Dialog)
        self.predictionMethodLabel.setStyleSheet("font-size:16pt; color:black")
        self.predictionMethodLabel.setLocale(
            QtCore.QLocale(QtCore.QLocale.Language.English, QtCore.QLocale.Country.UnitedKingdom))
        self.predictionMethodLabel.setObjectName("predictionMethodLabel")
        self.gridLayout.addWidget(self.predictionMethodLabel, 12, 1, 1, 1)
        self.cameraComboBox = QtWidgets.QComboBox(parent=Dialog)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.Expanding,
                                           QtWidgets.QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.cameraComboBox.sizePolicy().hasHeightForWidth())
        self.cameraComboBox.setSizePolicy(sizePolicy)
        self.cameraComboBox.setMinimumSize(QtCore.QSize(225, 0))
        self.cameraComboBox.setMaximumSize(QtCore.QSize(16777215, 24))
        self.cameraComboBox.setFocusPolicy(QtCore.Qt.FocusPolicy.WheelFocus)
        self.cameraComboBox.setAutoFillBackground(False)
        self.cameraComboBox.setStyleSheet("QComboBox {\n"
                                          "    height: 20px;\n"
                                          "    font-size: 16px;\n"
                                          "    border: 1px solid black;\n"
                                          "    border-radius: 3px;\n"
                                          "    padding: 1px 18px 1px 3px;\n"
                                          "    background: qlineargradient(x1: 0, y1: 0, x2: 0, y2: 1,\n"
                                          "                                 stop: 0 #E1E1E1, stop: 0.4 #DDDDDD,\n"
                                          "                                 stop: 0.5 #D8D8D8, stop: 1.0 #D3D3D3);\n"
                                          "}\n"
                                          "\n"
                                          "QComboBox:focus {\n"
                                          "    border: 2px solid black;\n"
                                          "}\n"
                                          "\n"
                                          "QComboBox:!editable, QComboBox::drop-down:editable {\n"
                                          "     background: qlineargradient(x1: 0, y1: 0, x2: 0, y2: 1,\n"
                                          "                                 stop: 0 #E1E1E1, stop: 0.4 #DDDDDD,\n"
                                          "                                 stop: 0.5 #D8D8D8, stop: 1.0 #D3D3D3);\n"
                                          "}\n"
                                          "\n"
                                          "QComboBox::drop-down {\n"
                                          "    border-top-right-radius: 3px; \n"
                                          "    border-bottom-right-radius: 3px;\n"
                                          "}\n"
                                          "\n"
                                          "QComboBox QAbstractItemView {\n"
                                          "    border: 1px solid black;    \n"
                                          "    background: white;\n"
                                          "    selection-background-color: #0096ff;\n"
                                          "}\n"
                                          "\n"
                                          "QComboBox::down-arrow {\n"
                                          "    image: url(View/Views/Media/arrow.png);\n"
                                          "    height: 16px; \n"
                                          "}")
        self.cameraComboBox.setLocale(
            QtCore.QLocale(QtCore.QLocale.Language.English, QtCore.QLocale.Country.UnitedKingdom))
        self.cameraComboBox.setEditable(True)
        self.cameraComboBox.setSizeAdjustPolicy(QtWidgets.QComboBox.SizeAdjustPolicy.AdjustToContents)
        self.cameraComboBox.setObjectName("cameraComboBox")
        self.cameraComboBox.addItem("")
        self.cameraComboBox.addItem("")
        self.gridLayout.addWidget(self.cameraComboBox, 11, 2, 1, 1)
        self.predictionMethodComboBox = QtWidgets.QComboBox(parent=Dialog)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.Expanding,
                                           QtWidgets.QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.predictionMethodComboBox.sizePolicy().hasHeightForWidth())
        self.predictionMethodComboBox.setSizePolicy(sizePolicy)
        self.predictionMethodComboBox.setMinimumSize(QtCore.QSize(225, 0))
        self.predictionMethodComboBox.setMaximumSize(QtCore.QSize(16777215, 24))
        self.predictionMethodComboBox.setFocusPolicy(QtCore.Qt.FocusPolicy.WheelFocus)
        self.predictionMethodComboBox.setAutoFillBackground(False)
        self.predictionMethodComboBox.setStyleSheet("QComboBox {\n"
                                                    "    height: 20px;\n"
                                                    "    font-size: 16px;\n"
                                                    "    border: 1px solid black;\n"
                                                    "    border-radius: 3px;\n"
                                                    "    padding: 1px 18px 1px 3px;\n"
                                                    "    background: qlineargradient(x1: 0, y1: 0, x2: 0, y2: 1,\n"
                                                    "                                 stop: 0 #E1E1E1, stop: 0.4 #DDDDDD,\n"
                                                    "                                 stop: 0.5 #D8D8D8, stop: 1.0 #D3D3D3);\n"
                                                    "}\n"
                                                    "\n"
                                                    "QComboBox:focus {\n"
                                                    "    border: 2px solid black;\n"
                                                    "}\n"
                                                    "\n"
                                                    "QComboBox:!editable, QComboBox::drop-down:editable {\n"
                                                    "     background: qlineargradient(x1: 0, y1: 0, x2: 0, y2: 1,\n"
                                                    "                                 stop: 0 #E1E1E1, stop: 0.4 #DDDDDD,\n"
                                                    "                                 stop: 0.5 #D8D8D8, stop: 1.0 #D3D3D3);\n"
                                                    "}\n"
                                                    "\n"
                                                    "QComboBox::drop-down {\n"
                                                    "    border-top-right-radius: 3px; \n"
                                                    "    border-bottom-right-radius: 3px;\n"
                                                    "}\n"
                                                    "\n"
                                                    "QComboBox QAbstractItemView {\n"
                                                    "    border: 1px solid black;    \n"
                                                    "    background: white;\n"
                                                    "    selection-background-color: #0096ff;\n"
                                                    "}\n"
                                                    "\n"
                                                    "QComboBox::down-arrow {\n"
                                                    "    image: url(View/Views/Media/arrow.png);\n"
                                                    "    height: 16px; \n"
                                                    "}")
        self.predictionMethodComboBox.setLocale(
            QtCore.QLocale(QtCore.QLocale.Language.English, QtCore.QLocale.Country.UnitedKingdom))
        self.predictionMethodComboBox.setEditable(True)
        self.predictionMethodComboBox.setSizeAdjustPolicy(QtWidgets.QComboBox.SizeAdjustPolicy.AdjustToContents)
        self.predictionMethodComboBox.setObjectName("predictionMethodComboBox")
        self.predictionMethodComboBox.addItem("")
        self.gridLayout.addWidget(self.predictionMethodComboBox, 12, 2, 1, 1)
        self.horizontalLayout.addLayout(self.gridLayout)

        self._retranslateUi(Dialog)
        QtCore.QMetaObject.connectSlotsByName(Dialog)
        Dialog.setTabOrder(self.nameComboBox, self.numCalibrationPointsComboBox)
        Dialog.setTabOrder(self.numCalibrationPointsComboBox, self.numTestPointsComboBox)
        Dialog.setTabOrder(self.numTestPointsComboBox, self.numSamplesPerPointComboBox)
        Dialog.setTabOrder(self.numSamplesPerPointComboBox, self.numCalibrationRoundsComboBox)
        Dialog.setTabOrder(self.numCalibrationRoundsComboBox, self.numTestRoundsComboBox)
        Dialog.setTabOrder(self.numTestRoundsComboBox, self.distanceToScreenComboBox)
        Dialog.setTabOrder(self.distanceToScreenComboBox, self.screenComboBox)
        Dialog.setTabOrder(self.screenComboBox, self.cameraComboBox)
        Dialog.setTabOrder(self.cameraComboBox, self.predictionMethodComboBox)
        Dialog.setTabOrder(self.predictionMethodComboBox, self.cancelButton)
        Dialog.setTabOrder(self.cancelButton, self.saveButton)

    def _retranslateUi(self, Dialog):
        _translate = QtCore.QCoreApplication.translate
        Dialog.setWindowTitle(_translate("Dialog", "Settings"))
        self.screenLabel.setText(_translate("Dialog", "Screen"))
        self.numTestPointsComboBox.setCurrentText(_translate("Dialog", "Default"))
        self.numTestPointsComboBox.setItemText(0, _translate("Dialog", "8"))
        self.numCalibrationPointsLabel.setText(_translate("Dialog", "Nº calibration points"))
        self.numTestPointsLabel.setText(_translate("Dialog", "Nº test points"))
        self.title.setText(_translate("Dialog", "Settings"))
        self.cameraLabel.setText(_translate("Dialog", "Camera"))
        self.nameLabel.setText(_translate("Dialog", "Name"))
        self.numTestRoundsLabel.setText(_translate("Dialog", "Nº test rounds"))
        self.numCalibrationPointsComboBox.setCurrentText(_translate("Dialog", "9"))
        self.numCalibrationPointsComboBox.setItemText(0, _translate("Dialog", "9"))
        self.numCalibrationPointsComboBox.setItemText(1, _translate("Dialog", "13"))
        self.cancelButton.setText(_translate("Dialog", "Cancel"))
        self.saveButton.setText(_translate("Dialog", "Save"))
        self.nameComboBox.setCurrentText(_translate("Dialog", "Carla"))
        self.nameComboBox.setItemText(0, _translate("Dialog", "Carla"))
        self.nameComboBox.setItemText(1, _translate("Dialog", "Selene"))
        self.nameComboBox.setItemText(2, _translate("Dialog", "Alejandro"))
        self.numCalibrationRoundsLabel.setText(_translate("Dialog", "Nº calibration rounds"))
        self.screenComboBox.setCurrentText(_translate("Dialog", "Carla\'s (14-inch screen)"))
        self.screenComboBox.setItemText(0, _translate("Dialog", "Carla\'s (14-inch screen)"))
        self.screenComboBox.setItemText(1, _translate("Dialog", "Selene\'s (15.6-inch screen)"))
        self.numSamplesPerPointLabel.setText(_translate("Dialog", "Nº samples/point"))
        self.distanceToScreenLabel.setText(_translate("Dialog", "Distance to screen (cm)"))
        self.predictionMethodLabel.setText(_translate("Dialog", "Prediction method"))
        self.cameraComboBox.setCurrentText(_translate("Dialog", "webcam"))
        self.cameraComboBox.setItemText(0, _translate("Dialog", "webcam"))
        self.cameraComboBox.setItemText(1, _translate("Dialog", "NAO\'s camera"))
        self.predictionMethodComboBox.setCurrentText(_translate("Dialog", "multiple linear regression"))
        self.predictionMethodComboBox.setItemText(0, _translate("Dialog", "multiple linear regression"))
