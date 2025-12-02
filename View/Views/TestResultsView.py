"""-----------------------------------------------------------------------------------------------------------------------------------
TestResultsView.py
-----------------------------------------------------------------------------------------------------------------------------------"""

from PyQt6 import QtCore, QtGui, QtWidgets


class TestResultsView(object):
    def setupUi(self, Dialog):
        Dialog.setObjectName("Dialog")
        Dialog.setWindowModality(QtCore.Qt.WindowModality.NonModal)
        Dialog.resize(896, 762)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.MinimumExpanding,
                                           QtWidgets.QSizePolicy.Policy.MinimumExpanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(Dialog.sizePolicy().hasHeightForWidth())
        Dialog.setSizePolicy(sizePolicy)
        icon = QtGui.QIcon()
        icon.addPixmap(QtGui.QPixmap(
            "presentation.jpeg"),
                       QtGui.QIcon.Mode.Normal, QtGui.QIcon.State.Off)
        Dialog.setWindowIcon(icon)
        Dialog.setStyleSheet("background: qlineargradient(x1: 0, y1: 0, x2: 0, y2: 1,\n"
                             "                             stop: 0 #E6F7FF, stop: 0.4 #C2E2FF,\n"
                             "                             stop: 0.5 #A0D2FF, stop: 1.0 #FFFFFF);")
        Dialog.setLocale(QtCore.QLocale(QtCore.QLocale.Language.English, QtCore.QLocale.Country.UnitedKingdom))
        Dialog.setModal(False)
        self.horizontalLayout = QtWidgets.QHBoxLayout(Dialog)
        self.horizontalLayout.setObjectName("horizontalLayout")
        self.gridLayout = QtWidgets.QGridLayout()
        self.gridLayout.setObjectName("gridLayout")
        self.plotGraphWithBetaButton = QtWidgets.QPushButton(parent=Dialog)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.MinimumExpanding,
                                           QtWidgets.QSizePolicy.Policy.MinimumExpanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.plotGraphWithBetaButton.sizePolicy().hasHeightForWidth())
        self.plotGraphWithBetaButton.setSizePolicy(sizePolicy)
        self.plotGraphWithBetaButton.setMinimumSize(QtCore.QSize(176, 163))
        font = QtGui.QFont()
        font.setPointSize(1)
        font.setBold(True)
        font.setKerning(True)
        self.plotGraphWithBetaButton.setFont(font)
        self.plotGraphWithBetaButton.setFocusPolicy(QtCore.Qt.FocusPolicy.NoFocus)
        self.plotGraphWithBetaButton.setAutoFillBackground(False)
        self.plotGraphWithBetaButton.setStyleSheet("QPushButton {\n"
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
        self.plotGraphWithBetaButton.setCheckable(False)
        self.plotGraphWithBetaButton.setObjectName("plotGraphWithBetaButton")
        self.gridLayout.addWidget(self.plotGraphWithBetaButton, 6, 3, 1, 1)
        spacerItem = QtWidgets.QSpacerItem(75, 75, QtWidgets.QSizePolicy.Policy.Fixed,
                                           QtWidgets.QSizePolicy.Policy.Minimum)
        self.gridLayout.addItem(spacerItem, 7, 4, 1, 1)
        self.attemptIDLabel = QtWidgets.QLabel(parent=Dialog)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.Preferred, QtWidgets.QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.attemptIDLabel.sizePolicy().hasHeightForWidth())
        self.attemptIDLabel.setSizePolicy(sizePolicy)
        self.attemptIDLabel.setMinimumSize(QtCore.QSize(0, 24))
        self.attemptIDLabel.setStyleSheet("font-size:16pt; color:black; background: none;")
        self.attemptIDLabel.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.attemptIDLabel.setObjectName("attemptIDLabel")
        self.gridLayout.addWidget(self.attemptIDLabel, 3, 3, 1, 1)
        self.exitButton = QtWidgets.QPushButton(parent=Dialog)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.Fixed, QtWidgets.QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.exitButton.sizePolicy().hasHeightForWidth())
        self.exitButton.setSizePolicy(sizePolicy)
        self.exitButton.setMinimumSize(QtCore.QSize(50, 50))
        self.exitButton.setFocusPolicy(QtCore.Qt.FocusPolicy.NoFocus)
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
        self.gridLayout.addWidget(self.exitButton, 0, 6, 1, 1)
        self.viewTableWithBetaButton = QtWidgets.QPushButton(parent=Dialog)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.MinimumExpanding,
                                           QtWidgets.QSizePolicy.Policy.MinimumExpanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.viewTableWithBetaButton.sizePolicy().hasHeightForWidth())
        self.viewTableWithBetaButton.setSizePolicy(sizePolicy)
        self.viewTableWithBetaButton.setMinimumSize(QtCore.QSize(176, 163))
        font = QtGui.QFont()
        font.setPointSize(1)
        font.setBold(True)
        font.setKerning(True)
        self.viewTableWithBetaButton.setFont(font)
        self.viewTableWithBetaButton.setFocusPolicy(QtCore.Qt.FocusPolicy.NoFocus)
        self.viewTableWithBetaButton.setAutoFillBackground(False)
        self.viewTableWithBetaButton.setStyleSheet("QPushButton {\n"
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
        self.viewTableWithBetaButton.setCheckable(False)
        self.viewTableWithBetaButton.setObjectName("viewTableWithBetaButton")
        self.gridLayout.addWidget(self.viewTableWithBetaButton, 6, 1, 1, 1)
        spacerItem1 = QtWidgets.QSpacerItem(75, 75, QtWidgets.QSizePolicy.Policy.Fixed,
                                            QtWidgets.QSizePolicy.Policy.Minimum)
        self.gridLayout.addItem(spacerItem1, 7, 2, 1, 1)
        self.savedFramesButton = QtWidgets.QPushButton(parent=Dialog)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.Fixed, QtWidgets.QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.savedFramesButton.sizePolicy().hasHeightForWidth())
        self.savedFramesButton.setSizePolicy(sizePolicy)
        self.savedFramesButton.setMinimumSize(QtCore.QSize(50, 50))
        self.savedFramesButton.setFocusPolicy(QtCore.Qt.FocusPolicy.NoFocus)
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
        icon2 = QtGui.QIcon()
        icon2.addPixmap(QtGui.QPixmap("View/Views/Media/frame.png"), QtGui.QIcon.Mode.Normal, QtGui.QIcon.State.Off)
        self.savedFramesButton.setIcon(icon2)
        self.savedFramesButton.setIconSize(QtCore.QSize(50, 50))
        self.savedFramesButton.setAutoDefault(False)
        self.savedFramesButton.setFlat(True)
        self.savedFramesButton.setObjectName("savedFramesButton")
        self.gridLayout.addWidget(self.savedFramesButton, 0, 0, 1, 1)
        spacerItem2 = QtWidgets.QSpacerItem(20, 20, QtWidgets.QSizePolicy.Policy.Minimum,
                                            QtWidgets.QSizePolicy.Policy.Fixed)
        self.gridLayout.addItem(spacerItem2, 2, 3, 1, 1)
        spacerItem3 = QtWidgets.QSpacerItem(20, 30, QtWidgets.QSizePolicy.Policy.Minimum,
                                            QtWidgets.QSizePolicy.Policy.Fixed)
        self.gridLayout.addItem(spacerItem3, 9, 3, 1, 1)
        self.numAttemptContainer = QtWidgets.QHBoxLayout()
        self.numAttemptContainer.setObjectName("numAttemptContainer")
        spacerItem4 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Policy.Expanding,
                                            QtWidgets.QSizePolicy.Policy.Minimum)
        self.numAttemptContainer.addItem(spacerItem4)
        self.attemptIDComboBox = QtWidgets.QComboBox(parent=Dialog)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.MinimumExpanding,
                                           QtWidgets.QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.attemptIDComboBox.sizePolicy().hasHeightForWidth())
        self.attemptIDComboBox.setSizePolicy(sizePolicy)
        self.attemptIDComboBox.setMinimumSize(QtCore.QSize(515, 24))
        self.attemptIDComboBox.setFocusPolicy(QtCore.Qt.FocusPolicy.NoFocus)
        self.attemptIDComboBox.setAutoFillBackground(False)
        self.attemptIDComboBox.setStyleSheet("QComboBox {\n"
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
                                             "    min-height: 96px;\n"
                                             "}\n"
                                             "\n"
                                             "QComboBox::down-arrow {\n"
                                             "    image: url(View/Views/Media/arrow.png);\n"
                                             "    height: 16px; \n"
                                             "}")
        self.attemptIDComboBox.setLocale(
            QtCore.QLocale(QtCore.QLocale.Language.English, QtCore.QLocale.Country.UnitedKingdom))
        self.attemptIDComboBox.setCurrentText("")
        self.attemptIDComboBox.setSizeAdjustPolicy(
            QtWidgets.QComboBox.SizeAdjustPolicy.AdjustToMinimumContentsLengthWithIcon)
        self.attemptIDComboBox.setPlaceholderText("Test timestamp / Calibration timestamp")
        self.attemptIDComboBox.setObjectName("attemptIDComboBox")
        self.numAttemptContainer.addWidget(self.attemptIDComboBox)
        spacerItem5 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Policy.Expanding,
                                            QtWidgets.QSizePolicy.Policy.Minimum)
        self.numAttemptContainer.addItem(spacerItem5)
        self.gridLayout.addLayout(self.numAttemptContainer, 4, 1, 1, 5)
        spacerItem6 = QtWidgets.QSpacerItem(20, 40, QtWidgets.QSizePolicy.Policy.Minimum,
                                            QtWidgets.QSizePolicy.Policy.Fixed)
        self.gridLayout.addItem(spacerItem6, 5, 3, 1, 1)
        self.title = QtWidgets.QLabel(parent=Dialog)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.Fixed, QtWidgets.QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.title.sizePolicy().hasHeightForWidth())
        self.title.setSizePolicy(sizePolicy)
        self.title.setMinimumSize(QtCore.QSize(354, 47))
        self.title.setStyleSheet("font-size:36pt; font-weight: bold; color:#0096ff; background: none;")
        self.title.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.title.setObjectName("title")
        self.gridLayout.addWidget(self.title, 1, 2, 1, 3)
        self.viewTableWithoutBetaButton = QtWidgets.QPushButton(parent=Dialog)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.MinimumExpanding,
                                           QtWidgets.QSizePolicy.Policy.MinimumExpanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.viewTableWithoutBetaButton.sizePolicy().hasHeightForWidth())
        self.viewTableWithoutBetaButton.setSizePolicy(sizePolicy)
        self.viewTableWithoutBetaButton.setMinimumSize(QtCore.QSize(176, 163))
        font = QtGui.QFont()
        font.setPointSize(1)
        font.setBold(True)
        font.setKerning(True)
        self.viewTableWithoutBetaButton.setFont(font)
        self.viewTableWithoutBetaButton.setFocusPolicy(QtCore.Qt.FocusPolicy.NoFocus)
        self.viewTableWithoutBetaButton.setAutoFillBackground(False)
        self.viewTableWithoutBetaButton.setStyleSheet("QPushButton {\n"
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
        self.viewTableWithoutBetaButton.setCheckable(False)
        self.viewTableWithoutBetaButton.setObjectName("viewTableWithoutBetaButton")
        self.gridLayout.addWidget(self.viewTableWithoutBetaButton, 8, 1, 1, 1)
        self.plotGraphWithoutBetaButton = QtWidgets.QPushButton(parent=Dialog)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.MinimumExpanding,
                                           QtWidgets.QSizePolicy.Policy.MinimumExpanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.plotGraphWithoutBetaButton.sizePolicy().hasHeightForWidth())
        self.plotGraphWithoutBetaButton.setSizePolicy(sizePolicy)
        self.plotGraphWithoutBetaButton.setMinimumSize(QtCore.QSize(176, 163))
        font = QtGui.QFont()
        font.setPointSize(1)
        font.setBold(True)
        font.setKerning(True)
        self.plotGraphWithoutBetaButton.setFont(font)
        self.plotGraphWithoutBetaButton.setFocusPolicy(QtCore.Qt.FocusPolicy.NoFocus)
        self.plotGraphWithoutBetaButton.setAutoFillBackground(False)
        self.plotGraphWithoutBetaButton.setStyleSheet("QPushButton {\n"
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
        self.plotGraphWithoutBetaButton.setCheckable(False)
        self.plotGraphWithoutBetaButton.setObjectName("plotGraphWithoutBetaButton")
        self.gridLayout.addWidget(self.plotGraphWithoutBetaButton, 8, 3, 1, 1)
        self.viewCSVFilesWithBetaButton = QtWidgets.QPushButton(parent=Dialog)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.MinimumExpanding,
                                           QtWidgets.QSizePolicy.Policy.MinimumExpanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.viewCSVFilesWithBetaButton.sizePolicy().hasHeightForWidth())
        self.viewCSVFilesWithBetaButton.setSizePolicy(sizePolicy)
        self.viewCSVFilesWithBetaButton.setMinimumSize(QtCore.QSize(176, 163))
        font = QtGui.QFont()
        font.setPointSize(1)
        font.setBold(True)
        font.setKerning(True)
        self.viewCSVFilesWithBetaButton.setFont(font)
        self.viewCSVFilesWithBetaButton.setFocusPolicy(QtCore.Qt.FocusPolicy.NoFocus)
        self.viewCSVFilesWithBetaButton.setAutoFillBackground(False)
        self.viewCSVFilesWithBetaButton.setStyleSheet("QPushButton {\n"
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
        self.viewCSVFilesWithBetaButton.setCheckable(False)
        self.viewCSVFilesWithBetaButton.setObjectName("viewCSVFilesWithBetaButton")
        self.gridLayout.addWidget(self.viewCSVFilesWithBetaButton, 6, 5, 1, 1)
        self.viewCSVFilesWithoutBetaButton = QtWidgets.QPushButton(parent=Dialog)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.MinimumExpanding,
                                           QtWidgets.QSizePolicy.Policy.MinimumExpanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.viewCSVFilesWithoutBetaButton.sizePolicy().hasHeightForWidth())
        self.viewCSVFilesWithoutBetaButton.setSizePolicy(sizePolicy)
        self.viewCSVFilesWithoutBetaButton.setMinimumSize(QtCore.QSize(176, 163))
        font = QtGui.QFont()
        font.setPointSize(1)
        font.setBold(True)
        font.setKerning(True)
        self.viewCSVFilesWithoutBetaButton.setFont(font)
        self.viewCSVFilesWithoutBetaButton.setFocusPolicy(QtCore.Qt.FocusPolicy.NoFocus)
        self.viewCSVFilesWithoutBetaButton.setAutoFillBackground(False)
        self.viewCSVFilesWithoutBetaButton.setStyleSheet("QPushButton {\n"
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
        self.viewCSVFilesWithoutBetaButton.setCheckable(False)
        self.viewCSVFilesWithoutBetaButton.setObjectName("viewCSVFilesWithoutBetaButton")
        self.gridLayout.addWidget(self.viewCSVFilesWithoutBetaButton, 8, 5, 1, 1)
        self.horizontalLayout.addLayout(self.gridLayout)

        self._retranslateUi(Dialog)
        QtCore.QMetaObject.connectSlotsByName(Dialog)
        Dialog.setTabOrder(self.savedFramesButton, self.exitButton)
        Dialog.setTabOrder(self.exitButton, self.attemptIDComboBox)
        Dialog.setTabOrder(self.attemptIDComboBox, self.viewTableWithBetaButton)
        Dialog.setTabOrder(self.viewTableWithBetaButton, self.plotGraphWithBetaButton)
        Dialog.setTabOrder(self.plotGraphWithBetaButton, self.viewCSVFilesWithBetaButton)
        Dialog.setTabOrder(self.viewCSVFilesWithBetaButton, self.viewTableWithoutBetaButton)
        Dialog.setTabOrder(self.viewTableWithoutBetaButton, self.plotGraphWithoutBetaButton)
        Dialog.setTabOrder(self.plotGraphWithoutBetaButton, self.viewCSVFilesWithoutBetaButton)

    def _retranslateUi(self, Dialog):
        _translate = QtCore.QCoreApplication.translate
        Dialog.setWindowTitle(_translate("Dialog", "Test results"))
        self.plotGraphWithBetaButton.setText(_translate("Dialog", "Plot graph\n"
                                                                  "(with ß)"))
        self.attemptIDLabel.setText(_translate("Dialog", "Attempt ID"))
        self.exitButton.setToolTip(_translate("Dialog", "Exit"))
        self.viewTableWithBetaButton.setText(_translate("Dialog", "View table\n"
                                                                  "(with ß)"))
        self.savedFramesButton.setToolTip(_translate("Dialog", "Saved frames"))
        self.title.setText(_translate("Dialog", "Test results"))
        self.viewTableWithoutBetaButton.setText(_translate("Dialog", "View table\n"
                                                                     "(without ß)"))
        self.plotGraphWithoutBetaButton.setText(_translate("Dialog", "Plot graph\n"
                                                                     "(without ß)"))
        self.viewCSVFilesWithBetaButton.setText(_translate("Dialog", "View\n"
                                                                     "CSV files\n"
                                                                     "(with ß)"))
        self.viewCSVFilesWithoutBetaButton.setText(_translate("Dialog", "View\n"
                                                                        "CSV files\n"
                                                                        "(without ß)"))
