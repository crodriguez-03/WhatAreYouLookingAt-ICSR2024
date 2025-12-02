"""-----------------------------------------------------------------------------------------------------------------------------------
InitView.py
-----------------------------------------------------------------------------------------------------------------------------------"""

from PyQt6 import QtCore, QtGui, QtWidgets


class InitView(object):
    def setupUi(self, Form):
        Form.setObjectName("Form")
        Form.setWindowModality(QtCore.Qt.WindowModality.ApplicationModal)
        Form.resize(726, 895)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.MinimumExpanding,
                                           QtWidgets.QSizePolicy.Policy.MinimumExpanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(Form.sizePolicy().hasHeightForWidth())
        Form.setSizePolicy(sizePolicy)
        Form.setCursor(QtGui.QCursor(QtCore.Qt.CursorShape.ArrowCursor))
        Form.setFocusPolicy(QtCore.Qt.FocusPolicy.NoFocus)
        icon = QtGui.QIcon()
        icon.addPixmap(QtGui.QPixmap("View/Views/Media/presentation.jpeg"), QtGui.QIcon.Mode.Normal, QtGui.QIcon.State.Off)
        Form.setWindowIcon(icon)
        Form.setWindowOpacity(1.0)
        Form.setStyleSheet("background: qlineargradient(x1: 0, y1: 0, x2: 0, y2: 1,\n"
                           "                             stop: 0 #E6F7FF, stop: 0.4 #C2E2FF,\n"
                           "                             stop: 0.5 #A0D2FF, stop: 1.0 #FFFFFF);")
        Form.setLocale(QtCore.QLocale(QtCore.QLocale.Language.English, QtCore.QLocale.Country.UnitedKingdom))
        self.horizontalLayout = QtWidgets.QHBoxLayout(Form)
        self.horizontalLayout.setObjectName("horizontalLayout")
        spacerItem = QtWidgets.QSpacerItem(40, 0, QtWidgets.QSizePolicy.Policy.MinimumExpanding,
                                           QtWidgets.QSizePolicy.Policy.Minimum)
        self.horizontalLayout.addItem(spacerItem)
        self.gridLayout = QtWidgets.QGridLayout()
        self.gridLayout.setObjectName("gridLayout")
        self.nameContainer = QtWidgets.QHBoxLayout()
        self.nameContainer.setObjectName("nameContainer")
        spacerItem1 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Policy.Expanding,
                                            QtWidgets.QSizePolicy.Policy.Minimum)
        self.nameContainer.addItem(spacerItem1)
        self.nameLineEdit = QtWidgets.QLineEdit(parent=Form)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.MinimumExpanding,
                                           QtWidgets.QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.nameLineEdit.sizePolicy().hasHeightForWidth())
        self.nameLineEdit.setSizePolicy(sizePolicy)
        self.nameLineEdit.setMinimumSize(QtCore.QSize(250, 40))
        self.nameLineEdit.setFocusPolicy(QtCore.Qt.FocusPolicy.StrongFocus)
        self.nameLineEdit.setStyleSheet(
            "border: 2px solid black; border-radius: 10px; font-size: 16px; background: white")
        self.nameLineEdit.setText("")
        self.nameLineEdit.setEchoMode(QtWidgets.QLineEdit.EchoMode.Normal)
        self.nameLineEdit.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.nameLineEdit.setReadOnly(False)
        self.nameLineEdit.setCursorMoveStyle(QtCore.Qt.CursorMoveStyle.LogicalMoveStyle)
        self.nameLineEdit.setClearButtonEnabled(True)
        self.nameLineEdit.setObjectName("nameLineEdit")
        self.nameContainer.addWidget(self.nameLineEdit)
        spacerItem2 = QtWidgets.QSpacerItem(40, 10, QtWidgets.QSizePolicy.Policy.Fixed,
                                            QtWidgets.QSizePolicy.Policy.Minimum)
        self.nameContainer.addItem(spacerItem2)
        self.startButton = QtWidgets.QPushButton(parent=Form)
        self.startButton.setEnabled(True)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.Fixed, QtWidgets.QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.startButton.sizePolicy().hasHeightForWidth())
        self.startButton.setSizePolicy(sizePolicy)
        self.startButton.setMinimumSize(QtCore.QSize(70, 40))
        font = QtGui.QFont()
        font.setPointSize(1)
        font.setBold(False)
        font.setKerning(True)
        self.startButton.setFont(font)
        self.startButton.setFocusPolicy(QtCore.Qt.FocusPolicy.StrongFocus)
        self.startButton.setAutoFillBackground(False)
        self.startButton.setStyleSheet(
            "QPushButton { background-color: #0096FF; border: 1px solid black; border-radius: 5px; color: white; font-size: 16px; font-weight: normal;} QPushButton:focus { border: 2px solid black; } QPushButton:pressed { background-color: #76D6FF; }\n"
            "")
        self.startButton.setCheckable(True)
        self.startButton.setObjectName("startButton")
        self.nameContainer.addWidget(self.startButton)
        spacerItem3 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Policy.Expanding,
                                            QtWidgets.QSizePolicy.Policy.Minimum)
        self.nameContainer.addItem(spacerItem3)
        self.gridLayout.addLayout(self.nameContainer, 7, 0, 1, 1)
        self.imageContainer = QtWidgets.QHBoxLayout()
        self.imageContainer.setObjectName("imageContainer")
        self.presentationImage = QtWidgets.QLabel(parent=Form)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.Maximum, QtWidgets.QSizePolicy.Policy.Maximum)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.presentationImage.sizePolicy().hasHeightForWidth())
        self.presentationImage.setSizePolicy(sizePolicy)
        self.presentationImage.setMaximumSize(QtCore.QSize(450, 300))
        self.presentationImage.setFrameShape(QtWidgets.QFrame.Shape.WinPanel)
        self.presentationImage.setFrameShadow(QtWidgets.QFrame.Shadow.Plain)
        self.presentationImage.setText("")
        self.presentationImage.setPixmap(QtGui.QPixmap("View/Views/Media/presentation.jpeg"))
        self.presentationImage.setScaledContents(True)
        self.presentationImage.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.presentationImage.setWordWrap(False)
        self.presentationImage.setObjectName("presentationImage")
        self.imageContainer.addWidget(self.presentationImage)
        self.gridLayout.addLayout(self.imageContainer, 2, 0, 1, 1)
        spacerItem4 = QtWidgets.QSpacerItem(20, 30, QtWidgets.QSizePolicy.Policy.Minimum,
                                            QtWidgets.QSizePolicy.Policy.Fixed)
        self.gridLayout.addItem(spacerItem4, 6, 0, 1, 1)
        spacerItem5 = QtWidgets.QSpacerItem(20, 20, QtWidgets.QSizePolicy.Policy.Minimum,
                                            QtWidgets.QSizePolicy.Policy.Fixed)
        self.gridLayout.addItem(spacerItem5, 0, 0, 1, 1)
        spacerItem6 = QtWidgets.QSpacerItem(20, 30, QtWidgets.QSizePolicy.Policy.Minimum,
                                            QtWidgets.QSizePolicy.Policy.Fixed)
        self.gridLayout.addItem(spacerItem6, 8, 0, 1, 1)
        spacerItem7 = QtWidgets.QSpacerItem(20, 30, QtWidgets.QSizePolicy.Policy.Minimum,
                                            QtWidgets.QSizePolicy.Policy.Fixed)
        self.gridLayout.addItem(spacerItem7, 3, 0, 1, 1)
        self.presentationText = QtWidgets.QTextBrowser(parent=Form)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.Minimum, QtWidgets.QSizePolicy.Policy.Minimum)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.presentationText.sizePolicy().hasHeightForWidth())
        self.presentationText.setSizePolicy(sizePolicy)
        self.presentationText.setMinimumSize(QtCore.QSize(600, 235))
        self.presentationText.setMouseTracking(False)
        self.presentationText.setFocusPolicy(QtCore.Qt.FocusPolicy.NoFocus)
        self.presentationText.setAcceptDrops(False)
        self.presentationText.setStyleSheet("border: 2px dotted black; background: white")
        self.presentationText.setInputMethodHints(QtCore.Qt.InputMethodHint.ImhNone)
        self.presentationText.setFrameShape(QtWidgets.QFrame.Shape.StyledPanel)
        self.presentationText.setFrameShadow(QtWidgets.QFrame.Shadow.Plain)
        self.presentationText.setVerticalScrollBarPolicy(QtCore.Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.presentationText.setHorizontalScrollBarPolicy(QtCore.Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.presentationText.setSizeAdjustPolicy(QtWidgets.QAbstractScrollArea.SizeAdjustPolicy.AdjustToContents)
        self.presentationText.setTabChangesFocus(False)
        self.presentationText.setOpenExternalLinks(True)
        self.presentationText.setObjectName("presentationText")
        self.gridLayout.addWidget(self.presentationText, 5, 0, 1, 1)
        self.authoryDescription = QtWidgets.QLabel(parent=Form)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.Fixed, QtWidgets.QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.authoryDescription.sizePolicy().hasHeightForWidth())
        self.authoryDescription.setSizePolicy(sizePolicy)
        self.authoryDescription.setMinimumSize(QtCore.QSize(600, 110))
        self.authoryDescription.setStyleSheet("background: none")
        self.authoryDescription.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.authoryDescription.setObjectName("authoryDescription")
        self.gridLayout.addWidget(self.authoryDescription, 9, 0, 1, 1)
        self.horizontalLayout.addLayout(self.gridLayout)
        spacerItem8 = QtWidgets.QSpacerItem(40, 0, QtWidgets.QSizePolicy.Policy.MinimumExpanding,
                                            QtWidgets.QSizePolicy.Policy.Minimum)
        self.horizontalLayout.addItem(spacerItem8)

        self._retranslateUi(Form)
        QtCore.QMetaObject.connectSlotsByName(Form)

    def _retranslateUi(self, Form):
        _translate = QtCore.QCoreApplication.translate
        Form.setWindowTitle(_translate("Form", "Init"))
        self.nameLineEdit.setPlaceholderText(_translate("Form", "Name"))
        self.startButton.setText(_translate("Form", "Start"))
        self.presentationText.setDocumentTitle(_translate("Form", "What are you looking at? "))
        self.presentationText.setHtml(_translate("Form",
                                                 "<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
                                                 "<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><title>What are you looking at? </title><style type=\"text/css\">\n"
                                                 "p, li { white-space: pre-wrap; }\n"
                                                 "hr { height: 1px; border-width: 0; }\n"
                                                 "li.unchecked::marker { content: \"\\2610\"; }\n"
                                                 "li.checked::marker { content: \"\\2612\"; }\n"
                                                 "</style></head><body style=\" font-family:\'.AppleSystemUIFont\'; font-size:13pt; font-weight:400; font-style:normal;\">\n"
                                                 "<p align=\"center\" style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-size:20px;\"><br /></p>\n"
                                                 "<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:36pt; font-weight:700; color:#0096ff;\">What are you looking at? </span></p>\n"
                                                 "<p align=\"center\" style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-size:18pt;\"><br /></p>\n"
                                                 "<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:18pt;\">This app implements this </span><a href=\"https://www.overleaf.com/project/6442f451bf731f5f82852c60\"><span style=\" font-size:18pt; text-decoration: underline; color:#094fd1;\">vision-based gaze estimation algorithm</span></a><span style=\" font-size:18pt;\">.</span></p>\n"
                                                 "<p align=\"center\" style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-size:18pt;\"><br /></p>\n"
                                                 "<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:18pt;\">It has a calibration process to train it and a test to evaluate its accuracy.</span></p>\n"
                                                 "<p align=\"center\" style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-size:18pt;\"><br /></p>\n"
                                                 "<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:18pt;\">Please, enter your </span><span style=\" font-size:18pt; font-weight:700;\">name</span><span style=\" font-size:18pt;\"> and press ENTER or the button \'Start\'.</span></p></body></html>"))
        self.authoryDescription.setText(
            _translate("Form", "This software has been developed by Carla Zou Yin Rodríguez-Rubio,\n"
                               "with the collaboration of Gemma Yebra-Berenguer, Selene Caro-Via and Josué Terrazas.\n"
                               "\n"
                               "La Salle Campus Barcelona - Universitat Ramon Llull\n"
                               "Octubre 2023"))

