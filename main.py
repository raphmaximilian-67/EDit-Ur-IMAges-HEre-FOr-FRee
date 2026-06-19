from PyQt5.QtCore import Qt
import os
from PyQt5.QtWidgets import(
    QApplication, QLabel, QWidget,
    QPushButton, QListWidget, QLineEdit, 
    QTextEdit, QInputDialog, QHBoxLayout, 
    QVBoxLayout, QFormLayout, QFileDialog,
)
from PyQt5.QtGui import QPixmap
from PIL import Image 
from PIL import ImageFilter
from PIL.ImageFilter import (
   BLUR, CONTOUR, DETAIL, EDGE_ENHANCE, EDGE_ENHANCE_MORE,
   EMBOSS, FIND_EDGES, SMOOTH, SMOOTH_MORE, SHARPEN,
   GaussianBlur, UnsharpMask
)
# filenames = os.listdir(workdir)

class ImageProcessor():
    def __init__(self):
        self.image = None
        self.dir = None
        self.filename = None
        self.save_dir = "Modified/"

    def loadImage(self, dir, filename):
        self.dir = dir
        self.filename = filename
        image_path = os.path.join(dir, filename)
        self.image = Image.open(image_path)
        
    def showImage(self, path):
        imago_labelo.hide()
        pixmapimage = QPixmap(path)
        w, h  = imago_labelo.width(), imago_labelo.height()
        pixmapimage = pixmapimage.scaled(w, h, Qt.KeepAspectRatio)
        imago_labelo.setPixmap(pixmapimage)
        imago_labelo.show()
        
    def saveImage(self):
        path = os.path.join(workdir, self.save_dir)
        if not os.path.exists(path) or not os.path.isdir(path):
            os.mkdir(path)
        fullname = os.path.join(path, self.filename)
        self.image.save(fullname)

    def do_bw(self):
        self.image = self.image.convert('L')
        self.saveImage()
        image_path = os.path.join(workdir, self.save_dir, self.filename)
        self.showImage(image_path)

    def do_left(self):
        self.image = self.image.transpose(Image.ROTATE_90)
        self.saveImage()
        image_path = os.path.join(workdir, self.save_dir, self.filename)
        self.showImage(image_path)

    def do_flip(self):
        self.image = self.image.transpose(Image.FLIP_LEFT_RIGHT)
        self.saveImage()
        image_path = os.path.join(workdir, self.save_dir, self.filename)
        self.showImage(image_path)


    def do_sharpen(self):
        self.image = self.image.filter(SHARPEN)
        self.saveImage()
        image_path = os.path.join(workdir, self.save_dir, self.filename)
        self.showImage(image_path)


    def do_right(self):
        self.image = self.image.transpose(Image.ROTATE_270)
        self.saveImage()
        image_path = os.path.join(workdir, self.save_dir, self.filename)
        self.showImage(image_path)


    

app = QApplication([])

win = QWidget()
win.setWindowTitle('Easy Editor')
win.resize(1200, 800)

column1 = QVBoxLayout()
column2 = QVBoxLayout()
linear1 = QHBoxLayout()
linear2 = QHBoxLayout()

bton_folder = QPushButton("Folder")
bton_lefto = QPushButton("Left")
bton_righto = QPushButton("Right")
bton_mirroro = QPushButton("Mirror")
bton_sharpnesso = QPushButton("Sharpness")
bton_bowo = QPushButton("B&W")

imago_labelo = QLabel("Image")

listo_imago = QListWidget()

column1.addWidget(bton_folder)
column1.addWidget(listo_imago)

linear1.addWidget(bton_lefto)
linear1.addWidget(bton_righto)
linear1.addWidget(bton_bowo)
linear1.addWidget(bton_sharpnesso)
linear1.addWidget(bton_mirroro)

column2.addWidget(imago_labelo)
column2.addLayout(linear1)

linear2.addLayout(column1, 20)
linear2.addLayout(column2, 80)

win.show()

workdir = ''
def chooseWorkdir():
    global workdir
    workdir = QFileDialog.getExistingDirectory()

def filter(filenames, extensions):
    result = []
    for filename in filenames:
        for ext in extensions:
           if filename.endswith(ext):
                result.append(filename)
    return result

def showFilenamesList():
    extensions = ('.jpg', '.jpeg', '.png', '.gif', '.bmp')
    chooseWorkdir()
    filenames = filter(os.listdir(workdir), extensions)
    
    listo_imago.clear()
    for filename in filenames:
        listo_imago.addItem(filename)

def showChosenImage():
    if listo_imago.currentRow() >= 0:
        filename = listo_imago.currentItem().text()
        workimago.loadImage(workdir, filename)
        workimago.showImage(os.path.join(workdir, workimago.filename))




workimago = ImageProcessor()
listo_imago.currentRowChanged.connect(showChosenImage)
bton_folder.clicked.connect(showFilenamesList)
bton_bowo.clicked.connect(workimago.do_bw)
bton_lefto.clicked.connect(workimago.do_left )
bton_righto.clicked.connect(workimago.do_right )
bton_sharpnesso.clicked.connect(workimago.do_sharpen )
bton_mirroro.clicked.connect(workimago.do_flip)


win.setLayout(linear2)


app.exec_()