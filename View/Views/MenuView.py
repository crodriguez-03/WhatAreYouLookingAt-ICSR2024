"""-----------------------------------------------------------------------------------------------------------------------------------
MenuView.py
-----------------------------------------------------------------------------------------------------------------------------------"""

from PyQt6 import QtCore, QtGui, QtWidgets


class MenuView(object):
    def setupUi(self, Form):
        Form.setObjectName("Form")
        Form.setEnabled(True)
        Form.resize(1129, 711)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.MinimumExpanding,
                                           QtWidgets.QSizePolicy.Policy.MinimumExpanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(Form.sizePolicy().hasHeightForWidth())
        Form.setSizePolicy(sizePolicy)
        icon = QtGui.QIcon()
        icon.addPixmap(QtGui.QPixmap("View/Views/Media/presentation.jpeg"), QtGui.QIcon.Mode.Normal, QtGui.QIcon.State.Off)
        Form.setWindowIcon(icon)
        Form.setStyleSheet("background: qlineargradient(x1: 0, y1: 0, x2: 0, y2: 1,\n"
                           "                             stop: 0 #E6F7FF, stop: 0.4 #C2E2FF,\n"
                           "                             stop: 0.5 #A0D2FF, stop: 1.0 #FFFFFF);")
        Form.setLocale(QtCore.QLocale(QtCore.QLocale.Language.English, QtCore.QLocale.Country.UnitedKingdom))
        self.horizontalLayout_2 = QtWidgets.QHBoxLayout(Form)
        self.horizontalLayout_2.setObjectName("horizontalLayout_2")
        self.gridLayout = QtWidgets.QGridLayout()
        self.gridLayout.setObjectName("gridLayout")
        spacerItem = QtWidgets.QSpacerItem(75, 75, QtWidgets.QSizePolicy.Policy.Fixed,
                                           QtWidgets.QSizePolicy.Policy.Minimum)
        self.gridLayout.addItem(spacerItem, 5, 4, 1, 1)
        self.title = QtWidgets.QLabel(parent=Form)
        self.title.setStyleSheet("font-size:36pt; font-weight:700; color: #0096FF; background: none")
        self.title.setLocale(QtCore.QLocale(QtCore.QLocale.Language.English, QtCore.QLocale.Country.UnitedKingdom))
        self.title.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.title.setObjectName("title")
        self.gridLayout.addWidget(self.title, 1, 3, 1, 5)
        self.exitButton = QtWidgets.QPushButton(parent=Form)
        self.exitButton.setFocusPolicy(QtCore.Qt.FocusPolicy.WheelFocus)
        self.exitButton.setStyleSheet("QPushButton:focus {\n"
                                      "    border: 1px solid black;\n"
                                      "}\n"
                                      "\n"
                                      "QToolTip {\n"
                                      "    background-color: white;\n"
                                      "}")
        self.exitButton.setLocale(QtCore.QLocale(QtCore.QLocale.Language.English, QtCore.QLocale.Country.UnitedKingdom))
        self.exitButton.setText("")
        icon1 = QtGui.QIcon()
        icon1.addPixmap(QtGui.QPixmap("View/Views/Media/exit.png"), QtGui.QIcon.Mode.Normal, QtGui.QIcon.State.Off)
        self.exitButton.setIcon(icon1)
        self.exitButton.setIconSize(QtCore.QSize(50, 50))
        self.exitButton.setAutoDefault(False)
        self.exitButton.setDefault(False)
        self.exitButton.setFlat(True)
        self.exitButton.setObjectName("exitButton")
        self.gridLayout.addWidget(self.exitButton, 0, 10, 1, 1)
        self.testButton = QtWidgets.QPushButton(parent=Form)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.Expanding,
                                           QtWidgets.QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.testButton.sizePolicy().hasHeightForWidth())
        self.testButton.setSizePolicy(sizePolicy)
        self.testButton.setMinimumSize(QtCore.QSize(163, 163))
        font = QtGui.QFont()
        font.setPointSize(1)
        font.setBold(True)
        font.setKerning(True)
        self.testButton.setFont(font)
        self.testButton.setFocusPolicy(QtCore.Qt.FocusPolicy.WheelFocus)
        self.testButton.setAutoFillBackground(False)
        self.testButton.setStyleSheet("QPushButton {\n"
                                      "    background-color: #0096FF;\n"
                                      "    border: 2px solid black;\n"
                                      "    border-radius: 30px;\n"
                                      "    color: white;\n"
                                      "    font-size: 24px;\n"
                                      "    font-weight: bold;\n"
                                      "}\n"
                                      "\n"
                                      "QPushButton:pressed {\n"
                                      "    background-color: #76D6FF;\n"
                                      "}\n"
                                      "\n"
                                      "QPushButton:focus {\n"
                                      "    border: 3px solid black;\n"
                                      "}")
        self.testButton.setLocale(QtCore.QLocale(QtCore.QLocale.Language.English, QtCore.QLocale.Country.UnitedKingdom))
        self.testButton.setCheckable(False)
        self.testButton.setObjectName("testButton")
        self.gridLayout.addWidget(self.testButton, 6, 3, 1, 1)
        spacerItem1 = QtWidgets.QSpacerItem(75, 75, QtWidgets.QSizePolicy.Policy.Fixed,
                                            QtWidgets.QSizePolicy.Policy.Minimum)
        self.gridLayout.addItem(spacerItem1, 5, 6, 1, 1)
        self.liveCamButton = QtWidgets.QPushButton(parent=Form)
        self.liveCamButton.setFocusPolicy(QtCore.Qt.FocusPolicy.WheelFocus)
        self.liveCamButton.setStyleSheet("QPushButton:focus {\n"
                                         "    border: 1px solid black;\n"
                                         "}\n"
                                         "\n"
                                         "QToolTip {\n"
                                         "    background-color: white;\n"
                                         "}")
        self.liveCamButton.setLocale(
            QtCore.QLocale(QtCore.QLocale.Language.English, QtCore.QLocale.Country.UnitedKingdom))
        self.liveCamButton.setText("")
        icon2 = QtGui.QIcon()
        icon2.addPixmap(QtGui.QPixmap("View/Views/Media/live.png"), QtGui.QIcon.Mode.Normal, QtGui.QIcon.State.Off)
        self.liveCamButton.setIcon(icon2)
        self.liveCamButton.setIconSize(QtCore.QSize(50, 50))
        self.liveCamButton.setFlat(True)
        self.liveCamButton.setObjectName("liveCamButton")
        self.gridLayout.addWidget(self.liveCamButton, 0, 9, 1, 1)
        self.testResultsButton = QtWidgets.QPushButton(parent=Form)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.Expanding,
                                           QtWidgets.QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.testResultsButton.sizePolicy().hasHeightForWidth())
        self.testResultsButton.setSizePolicy(sizePolicy)
        self.testResultsButton.setMinimumSize(QtCore.QSize(163, 163))
        font = QtGui.QFont()
        font.setPointSize(1)
        font.setBold(True)
        font.setKerning(True)
        self.testResultsButton.setFont(font)
        self.testResultsButton.setFocusPolicy(QtCore.Qt.FocusPolicy.WheelFocus)
        self.testResultsButton.setAutoFillBackground(False)
        self.testResultsButton.setStyleSheet("QPushButton {\n"
                                             "    background-color: #0096FF;\n"
                                             "    border: 2px solid black;\n"
                                             "    border-radius: 30px;\n"
                                             "    color: white;\n"
                                             "    font-size: 24px;\n"
                                             "    font-weight: bold;\n"
                                             "}\n"
                                             "\n"
                                             "QPushButton:pressed {\n"
                                             "    background-color: #76D6FF;\n"
                                             "}\n"
                                             "\n"
                                             "QPushButton:focus {\n"
                                             "    border: 3px solid black;\n"
                                             "}")
        self.testResultsButton.setLocale(
            QtCore.QLocale(QtCore.QLocale.Language.English, QtCore.QLocale.Country.UnitedKingdom))
        self.testResultsButton.setCheckable(False)
        self.testResultsButton.setObjectName("testResultsButton")
        self.gridLayout.addWidget(self.testResultsButton, 6, 5, 1, 1)
        self.calibrationResultsButton = QtWidgets.QPushButton(parent=Form)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.Expanding,
                                           QtWidgets.QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.calibrationResultsButton.sizePolicy().hasHeightForWidth())
        self.calibrationResultsButton.setSizePolicy(sizePolicy)
        self.calibrationResultsButton.setMinimumSize(QtCore.QSize(163, 163))
        font = QtGui.QFont()
        font.setPointSize(1)
        font.setBold(True)
        font.setKerning(True)
        self.calibrationResultsButton.setFont(font)
        self.calibrationResultsButton.setFocusPolicy(QtCore.Qt.FocusPolicy.WheelFocus)
        self.calibrationResultsButton.setAutoFillBackground(False)
        self.calibrationResultsButton.setStyleSheet("QPushButton {\n"
                                                    "    background-color: #0096FF;\n"
                                                    "    border: 2px solid black;\n"
                                                    "    border-radius: 30px;\n"
                                                    "    color: white;\n"
                                                    "    font-size: 24px;\n"
                                                    "    font-weight: bold;\n"
                                                    "}\n"
                                                    "\n"
                                                    "QPushButton:pressed {\n"
                                                    "    background-color: #76D6FF;\n"
                                                    "}\n"
                                                    "\n"
                                                    "QPushButton:focus {\n"
                                                    "    border: 3px solid black;\n"
                                                    "}")
        self.calibrationResultsButton.setLocale(
            QtCore.QLocale(QtCore.QLocale.Language.English, QtCore.QLocale.Country.UnitedKingdom))
        self.calibrationResultsButton.setCheckable(False)
        self.calibrationResultsButton.setObjectName("calibrationResultsButton")
        self.gridLayout.addWidget(self.calibrationResultsButton, 4, 5, 1, 1)
        self.calibrationButton = QtWidgets.QPushButton(parent=Form)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.Expanding,
                                           QtWidgets.QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.calibrationButton.sizePolicy().hasHeightForWidth())
        self.calibrationButton.setSizePolicy(sizePolicy)
        self.calibrationButton.setMinimumSize(QtCore.QSize(163, 163))
        font = QtGui.QFont()
        font.setPointSize(1)
        font.setBold(True)
        font.setKerning(True)
        self.calibrationButton.setFont(font)
        self.calibrationButton.setFocusPolicy(QtCore.Qt.FocusPolicy.WheelFocus)
        self.calibrationButton.setToolTip("")
        self.calibrationButton.setAutoFillBackground(False)
        self.calibrationButton.setStyleSheet("QPushButton {\n"
                                             "    background-color: #0096FF;\n"
                                             "    border: 2px solid black;\n"
                                             "    border-radius: 30px;\n"
                                             "    color: white;\n"
                                             "    font-size: 24px;\n"
                                             "    font-weight: bold;\n"
                                             "}\n"
                                             "\n"
                                             "QPushButton:pressed {\n"
                                             "    background-color: #76D6FF;\n"
                                             "}\n"
                                             "\n"
                                             "QPushButton:focus {\n"
                                             "    border: 3px solid black;\n"
                                             "}")
        self.calibrationButton.setLocale(
            QtCore.QLocale(QtCore.QLocale.Language.English, QtCore.QLocale.Country.UnitedKingdom))
        self.calibrationButton.setChecked(False)
        self.calibrationButton.setObjectName("calibrationButton")
        self.gridLayout.addWidget(self.calibrationButton, 4, 3, 1, 1)
        spacerItem2 = QtWidgets.QSpacerItem(50, 75, QtWidgets.QSizePolicy.Policy.MinimumExpanding,
                                            QtWidgets.QSizePolicy.Policy.Minimum)
        self.gridLayout.addItem(spacerItem2, 5, 2, 1, 1)
        self.testStatsButton = QtWidgets.QPushButton(parent=Form)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.Expanding,
                                           QtWidgets.QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.testStatsButton.sizePolicy().hasHeightForWidth())
        self.testStatsButton.setSizePolicy(sizePolicy)
        self.testStatsButton.setMinimumSize(QtCore.QSize(163, 163))
        font = QtGui.QFont()
        font.setPointSize(1)
        font.setBold(True)
        font.setKerning(True)
        self.testStatsButton.setFont(font)
        self.testStatsButton.setFocusPolicy(QtCore.Qt.FocusPolicy.WheelFocus)
        self.testStatsButton.setAutoFillBackground(False)
        self.testStatsButton.setStyleSheet("QPushButton {\n"
                                           "    background-color: #0096FF;\n"
                                           "    border: 2px solid black;\n"
                                           "    border-radius: 30px;\n"
                                           "    color: white;\n"
                                           "    font-size: 24px;\n"
                                           "    font-weight: bold;\n"
                                           "}\n"
                                           "\n"
                                           "QPushButton:pressed {\n"
                                           "    background-color: #76D6FF;\n"
                                           "}\n"
                                           "\n"
                                           "QPushButton:focus {\n"
                                           "    border: 3px solid black;\n"
                                           "}")
        self.testStatsButton.setLocale(
            QtCore.QLocale(QtCore.QLocale.Language.English, QtCore.QLocale.Country.UnitedKingdom))
        self.testStatsButton.setCheckable(False)
        self.testStatsButton.setObjectName("testStatsButton")
        self.gridLayout.addWidget(self.testStatsButton, 6, 7, 1, 1)
        spacerItem3 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Policy.Minimum,
                                            QtWidgets.QSizePolicy.Policy.Fixed)
        self.gridLayout.addItem(spacerItem3, 7, 5, 1, 1)
        self.welcomeMessage = QtWidgets.QLabel(parent=Form)
        self.welcomeMessage.setStyleSheet("font-size:24pt; font-weight:500; color:black; background: none")
        self.welcomeMessage.setLocale(
            QtCore.QLocale(QtCore.QLocale.Language.English, QtCore.QLocale.Country.UnitedKingdom))
        self.welcomeMessage.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.welcomeMessage.setObjectName("welcomeMessage")
        self.gridLayout.addWidget(self.welcomeMessage, 2, 4, 1, 3)
        self.settingsButton = QtWidgets.QPushButton(parent=Form)
        self.settingsButton.setFocusPolicy(QtCore.Qt.FocusPolicy.WheelFocus)
        self.settingsButton.setStyleSheet("QPushButton:focus {\n"
                                          "    border: 1px solid black;\n"
                                          "}\n"
                                          "\n"
                                          "QToolTip {\n"
                                          "    background-color: white;\n"
                                          "}")
        self.settingsButton.setLocale(
            QtCore.QLocale(QtCore.QLocale.Language.English, QtCore.QLocale.Country.UnitedKingdom))
        self.settingsButton.setText("")
        icon3 = QtGui.QIcon()
        icon3.addPixmap(QtGui.QPixmap("View/Views/Media/settings.png"), QtGui.QIcon.Mode.Normal, QtGui.QIcon.State.Off)
        self.settingsButton.setIcon(icon3)
        self.settingsButton.setIconSize(QtCore.QSize(50, 50))
        self.settingsButton.setShortcut("")
        self.settingsButton.setAutoDefault(False)
        self.settingsButton.setDefault(False)
        self.settingsButton.setFlat(True)
        self.settingsButton.setObjectName("settingsButton")
        self.gridLayout.addWidget(self.settingsButton, 0, 0, 1, 1)
        spacerItem4 = QtWidgets.QSpacerItem(50, 75, QtWidgets.QSizePolicy.Policy.MinimumExpanding,
                                            QtWidgets.QSizePolicy.Policy.Minimum)
        self.gridLayout.addItem(spacerItem4, 5, 8, 1, 1)
        self.calibrationStatsButton = QtWidgets.QPushButton(parent=Form)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.Expanding,
                                           QtWidgets.QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.calibrationStatsButton.sizePolicy().hasHeightForWidth())
        self.calibrationStatsButton.setSizePolicy(sizePolicy)
        self.calibrationStatsButton.setMinimumSize(QtCore.QSize(163, 163))
        font = QtGui.QFont()
        font.setPointSize(1)
        font.setBold(True)
        font.setKerning(True)
        self.calibrationStatsButton.setFont(font)
        self.calibrationStatsButton.setFocusPolicy(QtCore.Qt.FocusPolicy.WheelFocus)
        self.calibrationStatsButton.setAutoFillBackground(False)
        self.calibrationStatsButton.setStyleSheet("QPushButton {\n"
                                                  "    background-color: #0096FF;\n"
                                                  "    border: 2px solid black;\n"
                                                  "    border-radius: 30px;\n"
                                                  "    color: white;\n"
                                                  "    font-size: 24px;\n"
                                                  "    font-weight: bold;\n"
                                                  "}\n"
                                                  "\n"
                                                  "QPushButton:pressed {\n"
                                                  "    background-color: #76D6FF;\n"
                                                  "}\n"
                                                  "\n"
                                                  "QPushButton:focus {\n"
                                                  "    border: 3px solid black;\n"
                                                  "}")
        self.calibrationStatsButton.setLocale(
            QtCore.QLocale(QtCore.QLocale.Language.English, QtCore.QLocale.Country.UnitedKingdom))
        self.calibrationStatsButton.setCheckable(False)
        self.calibrationStatsButton.setObjectName("calibrationStatsButton")
        self.gridLayout.addWidget(self.calibrationStatsButton, 4, 7, 1, 1)
        spacerItem5 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Policy.Minimum,
                                            QtWidgets.QSizePolicy.Policy.Fixed)
        self.gridLayout.addItem(spacerItem5, 3, 5, 1, 1)
        self.savedFramesButton = QtWidgets.QPushButton(parent=Form)
        self.savedFramesButton.setFocusPolicy(QtCore.Qt.FocusPolicy.WheelFocus)
        self.savedFramesButton.setStyleSheet("QPushButton:focus {\n"
                                             "    border: 1px solid black;\n"
                                             "}\n"
                                             "\n"
                                             "QToolTip {\n"
                                             "    background-color: white;\n"
                                             "}")
        self.savedFramesButton.setLocale(
            QtCore.QLocale(QtCore.QLocale.Language.English, QtCore.QLocale.Country.UnitedKingdom))
        self.savedFramesButton.setText("")
        icon4 = QtGui.QIcon()
        icon4.addPixmap(QtGui.QPixmap("View/Views/Media/frame.png"), QtGui.QIcon.Mode.Normal, QtGui.QIcon.State.Off)
        self.savedFramesButton.setIcon(icon4)
        self.savedFramesButton.setIconSize(QtCore.QSize(50, 50))
        self.savedFramesButton.setFlat(True)
        self.savedFramesButton.setObjectName("savedFramesButton")
        self.gridLayout.addWidget(self.savedFramesButton, 0, 1, 1, 1)
        self.horizontalLayout_2.addLayout(self.gridLayout)

        self._retranslateUi(Form)
        QtCore.QMetaObject.connectSlotsByName(Form)
        Form.setTabOrder(self.settingsButton, self.savedFramesButton)
        Form.setTabOrder(self.savedFramesButton, self.liveCamButton)
        Form.setTabOrder(self.liveCamButton, self.exitButton)
        Form.setTabOrder(self.exitButton, self.calibrationButton)
        Form.setTabOrder(self.calibrationButton, self.calibrationResultsButton)
        Form.setTabOrder(self.calibrationResultsButton, self.calibrationStatsButton)
        Form.setTabOrder(self.calibrationStatsButton, self.testButton)
        Form.setTabOrder(self.testButton, self.testResultsButton)
        Form.setTabOrder(self.testResultsButton, self.testStatsButton)

    def _retranslateUi(self, Form):
        _translate = QtCore.QCoreApplication.translate
        Form.setWindowTitle(_translate("Form", "Menu"))
        self.title.setText(_translate("Form", "Gaze Estimation Algorithm"))
        self.exitButton.setToolTip(_translate("Form", "Exit"))
        self.testButton.setText(_translate("Form", "Test"))
        self.liveCamButton.setToolTip(_translate("Form", "Live Cam"))
        self.testResultsButton.setText(_translate("Form", "Test\n"
                                                          "results"))
        self.calibrationResultsButton.setText(_translate("Form", "Calibration\n"
                                                                 "results"))
        self.calibrationButton.setText(_translate("Form", "Calibration"))
        self.testStatsButton.setText(_translate("Form", "Test\n"
                                                        "stats"))
        self.welcomeMessage.setText(_translate("Form", "Welcome!"))
        self.settingsButton.setToolTip(_translate("Form", "Settings"))
        self.calibrationStatsButton.setText(_translate("Form", "Calibration\n"
                                                               "stats"))
        self.savedFramesButton.setToolTip(_translate("Form", "Saved frames"))
