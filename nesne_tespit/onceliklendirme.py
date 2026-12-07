from tkinter import *
from PIL import ImageTk, Image
import cv2

pencere = Tk()
img = Image.open("arkaplanrsmi.jpeg")
photo = ImageTk.PhotoImage(img)
lab = Label(image=photo).place(x=0, y=0)
pencere.title("Yüz Tanıma")
pencere.geometry("900x550+300+100")
uygulama = Frame(pencere)
uygulama.grid()
ucCascade = cv2.CascadeClassifier('cars.xml')
ikiCascade = cv2.CascadeClassifier('palm.xml')
birCascade = cv2.CascadeClassifier('haarcascade_eye.xml')


def b1():
    # kameranın açılacağı butana fonksiyon verdiğimiz yer

    def kamera_sec(kno):
        kamera = cv2.VideoCapture(kno)
        # kamera = cv2.VideoCapture('xyz.mp4')

        kamera.set(3, 640)  # genişlik
        kamera.set(4, 480)  # yukseklik
        return kamera

    kamera = kamera_sec(0)

    while True:
        ret, imaj = kamera.read()

        gri = cv2.cvtColor(imaj, cv2.COLOR_BGR2GRAY)
        bir = birCascade.detectMultiScale(
            gri,
            scaleFactor=1.5,
            minNeighbors=5,
            minSize=(15, 15)
        )

        iki = ikiCascade.detectMultiScale(
            gri,
            scaleFactor=1.1,
            minNeighbors=3,
            minSize=(15, 15)
        )

        uc = ucCascade.detectMultiScale(
            gri,
            scaleFactor=1.5,
            minNeighbors=5,
            minSize=(15, 15)
        )
        if (len(bir) >= 1):
            for (x, y, w, h) in bir:
                cv2.rectangle(imaj, (x, y), (x + w, y + h), (255, 0, 0), 2)
                roi_gray = gri[y:y + h, x:x + w]
                roi_color = imaj[y:y + h, x:x + w]

        elif (len(bir) == 0 & len(iki) >= 1 & len(uc) == 0):
            for (x, y, w, h) in iki:
                cv2.rectangle(imaj, (x, y), (x + w, y + h), (0, 255, 0), 2)
                roi_gray = gri[y:y + h, x:x + w]
                roi_color = imaj[y:y + h, x:x + w]

        elif (len(bir) == 0 & len(iki) == 0 & len(uc) >= 1):
            for (x, y, w, h) in uc:
                cv2.rectangle(imaj, (x, y), (x + w, y + h), (0, 0, 255), 2)
                roi_gray = gri[y:y + h, x:x + w]
                roi_color = imaj[y:y + h, x:x + w]

        cv2.imshow('kare', imaj)

        k = cv2.waitKey(1) & 0xff
        if k == 27 or k == ord('q'):  # çıkış için 'ESC' veya 'q'
            break

    if kamera:
        kamera.release()

    cv2.destroyAllWindows()
    return "kodcalisti"


def b2():  # videonun açılacağı butona fonksiyon vereceğimiz yer

    kamera = cv2.VideoCapture("video1.avi")
    kamera.set(3, 640)  # genişlik
    kamera.set(4, 480)  # yukseklik

    while True:
        ret, imaj = kamera.read()

        gri = cv2.cvtColor(imaj, cv2.COLOR_BGR2GRAY)
        bir = birCascade.detectMultiScale(
            gri,
            scaleFactor=1.2,
            minNeighbors=5,
            minSize=(5, 5)
        )

        iki = ikiCascade.detectMultiScale(
            gri,
            scaleFactor=1.2,
            minNeighbors=5,
            minSize=(5, 5)
        )

        uc = ucCascade.detectMultiScale(
            gri,
            scaleFactor=1.2,
            minNeighbors=5,
            minSize=(5, 5)
        )
        if (len(bir) >= 1):
            for (x, y, w, h) in bir:
                cv2.rectangle(imaj, (x, y), (x + w, y + h), (255, 0, 0), 2)
                roi_gray = gri[y:y + h, x:x + w]
                roi_color = imaj[y:y + h, x:x + w]

        elif (len(bir) == 0 & len(iki) >= 1 & len(uc) == 0):
            for (x, y, w, h) in iki:
                cv2.rectangle(imaj, (x, y), (x + w, y + h), (0, 255, 0), 2)
                roi_gray = gri[y:y + h, x:x + w]
                roi_color = imaj[y:y + h, x:x + w]

        elif (len(bir) == 0 & len(iki) == 0 & len(uc) >= 1):
            for (x, y, w, h) in uc:
                cv2.rectangle(imaj, (x, y), (x + w, y + h), (0, 0, 255), 2)
                roi_gray = gri[y:y + h, x:x + w]
                roi_color = imaj[y:y + h, x:x + w]

        cv2.imshow('kare', imaj)
        k = cv2.waitKey(1) & 0xff
        if k == 27 or k == ord('q'):  # çıkış için 'ESC' veya 'q'
            break

    if kamera:
        kamera.release()

    cv2.destroyAllWindows()
    return "video acildi"


def button1():
    pencere.destroy()
    pencere1 = Tk()
    img1 = Image.open("arkaplanrsmi.jpeg")
    photo1 = ImageTk.PhotoImage(img1)
    lab = Label(image=photo1).place(x=0, y=0)
    pencere1.title("Yüz Tanıma")
    pencere1.geometry("900x550+300+100")
    buton3 = Button(text="Kamerayı Aç", fg="white", bg="black", width=50, height=5, command=b1)
    buton3.grid(padx=250, pady=100)
    buton4 = Button(text="Video Aç", fg="white", bg="black", width=50, height=5, command=b2)
    buton4.grid(padx=50, pady=0)
    pencere1.mainloop()
    return "button1 acildi"


buton7 = Button(text="Burak İŞBAKAN", fg="white", bg="black", width=50, height=5)
buton8 = Button(text="Ömer DENİZ", fg="white", bg="black", width=50, height=5)
buton9 = Button(text="Sadık AKGÜN", fg="white", bg="black", width=50, height=5)
buton10 = Button(text="Alperen TOKER", fg="white", bg="black", width=50, height=5)
buton11 = Button(text="Geri Dön", fg="white", bg="black", width=50, height=5)


def button2():
    pencere.destroy()
    pencere1 = Tk()
    img1 = Image.open("arkaplanrsmi.jpeg")
    photo1 = ImageTk.PhotoImage(img1)
    lab = Label(image=photo1).place(x=0, y=0)
    pencere1.title("Hakkında")
    pencere1.geometry("900x550+300+100")

    def button3():
        buton7.destroy()
        buton8.destroy()
        buton9.destroy()
        buton10.destroy()
        buton11.destroy()
        label = Label(text="Karadeniz Teknik Üniversitesi 3.sınıf öğrencisi\n"
                           "369508 Burak İşbakan", fg="white", bg="black", width=100, height=5)
        label.grid(padx=90, pady=50)
        return "button3 acildi"

    def button4():
        buton7.destroy()
        buton8.destroy()
        buton9.destroy()
        buton10.destroy()
        buton11.destroy()
        label = Label(text="Karadeniz Teknik Üniversitesi 3.sınıf öğrencisi\n "
                         "369514 Ömer Deniz", fg="white", bg="black", width=100, height=5)
        label.grid(padx=90, pady=50)
        return "button4 acildi"

    def button5():
        buton7.destroy()
        buton8.destroy()
        buton9.destroy()
        buton10.destroy()
        buton11.destroy()
        label = Label(text="Karadeniz Teknik Üniversitesi 3.sınıf öğrencisi\n "
                           "374766 Sadık Akgün", fg="white", bg="black", width=100, height=5)
        label.grid(padx=90, pady=50)
        return "button5 acildi"

    def button6():
        buton7.destroy()
        buton8.destroy()
        buton9.destroy()
        buton10.destroy()
        buton11.destroy()
        label = Label(text="Karadeniz Teknik Üniversitesi 3.sınıf öğrencisi\n "
                           "369544 Alperen Toker", fg="white", bg="black", width=100, height=5)
        label.grid(padx=90, pady=50)
        return "button6 acildi"

    buton7 = Button(text="Burak İŞBAKAN", fg="white", bg="black", width=50, height=5, command=button3)
    buton7.grid(padx=250, pady=10)

    buton8 = Button(text="Ömer DENİZ", fg="white", bg="black", width=50, height=5, command=button4)
    buton8.grid(padx=50, pady=10)
    buton9 = Button(text="Sadık AKGÜN", fg="white", bg="black", width=50, height=5, command=button5)
    buton9.grid(padx=50, pady=10)
    buton10 = Button(text="Alperen TOKER", fg="white", bg="black", width=50, height=5, command=button6)
    buton10.grid(padx=50, pady=10)
    buton11 = Button(text="Çıkış", fg="white", bg="black", width=50, height=5, command=exit)
    buton11.grid(padx=50, pady=10)
    pencere1.mainloop()
    return "button2 acildi"


def button7():
    pencere.destroy()
    pencere1 = Tk()
    img1 = Image.open("arkaplanrsmi.jpeg")
    photo1 = ImageTk.PhotoImage(img1)
    lab = Label(image=photo1).place(x=0, y=0)
    pencere1.title("Hakkında")
    pencere1.geometry("900x550+300+100")
    label = Label(text="Uygulama toplamda 3 tane ayrı hedef tespiti üzerine çalışmaktadır.Bu hedefler\n"
                       "1.Göz tanıma\n"
                       "2.Avuç içi tanıma\n"
                       "3.Arabaları tanıma\n"
                       "Kamera açık iken ekrandaki hedef tespiti için en yüksek öncelik gözdedir.\n"
                       "Sonra avuç içindedir.Uygulamayı test etmek için pytest kullanılmıştır.\nTest için"
                       "ayrı bir sınıflandırma yapılmıştır",
                        fg="white", bg="black", width=100, height=15)
    label.grid(padx=90, pady=50)
    pencere1.mainloop()
    return "button7 acildi"


def button3():
    label = Label(text="---\n "
                       "---", fg="white", bg="black", width=100, height=5)
    label.grid(padx=90, pady=50)
    return "button3 acildi"


def button4():
    label = Label(text="---\n "
                       "---", fg="white", bg="black", width=100, height=5)
    label.grid(padx=90, pady=50)
    return "button4 acildi"


def button5():
    label = Label(text="---\n "
                       "---", fg="white", bg="black", width=100, height=5)
    label.grid(padx=90, pady=50)
    return "button5 acildi"


def button6():
    label = Label(text="---\n "
                       "---", fg="white", bg="black", width=100, height=5)
    label.grid(padx=90, pady=50)
    return "button6 calisti"


def pencere1_func():
    pencere1 = Tk()
    return "pencere1"
    return pencere1


"""def pencere1_ozellik():

    pencere1_ozellik().title("Yüz Tanıma")
    pencere1_ozellik().geometry("900x550+300+100")
    return pencere1_ozellik()"""


def img1_func():
    img1 = Image.open("arkaplanrsmi.jpeg")
    photo1 = ImageTk.PhotoImage(img1)
    lab = Label(image=photo1).place(x=0, y=0)
    return "img1"
    return img1, photo1, lab


def buton3_func():
    buton3 = Button(text="Kamerayı Aç", fg="white", bg="black", width=50, height=5, command=b1)
    buton3.grid(padx=250, pady=100)
    return "buton3"
    return buton3


def buton4_func():
    buton4 = Button(text="Video Aç", fg="white", bg="black", width=50, height=5, command=b2)
    buton4.grid(padx=50, pady=0)
    return "buton4"
    return buton4


def buton1_func():
    buton1 = Button(text="Başla", fg="white", bg="black", width=50, height=5, command=button1)
    buton1.grid(padx=250, pady=25)
    return "buton1"
    return buton1


def buton2_func():
    buton2 = Button(text="çıkış", fg="white", bg="black", width=50, height=5, command=exit)
    buton2.grid(padx=50, pady=25)
    return "buton2"
    return buton2


def buton5_func():
    buton5 = Button(text="Hakkında", fg="white", bg="black", width=50, height=5, command=button7)
    buton5.grid(padx=50, pady=25)
    return "buton5"
    return buton5


def buton6_func():
    buton6 = Button(text="Yapımcılar", fg="white", bg="black", width=50, height=5, command=button2)
    buton6.grid(padx=50, pady=25)
    return "buton6"
    return buton6


def buton7_func():
    buton7 = Button(text="Burak İŞBAKAN", fg="white", bg="black", width=50, height=5)
    buton7.grid(padx=50, pady=25)
    return "buton7"
    return buton7


def buton8_func():
    buton8 = Button(text="Ömer DENİZ", fg="white", bg="black", width=50, height=5)
    buton8.grid(padx=50, pady=25)
    return "buton8"
    return buton8


def buton9_func():
    buton9 = Button(text="Sadık AKGÜN", fg="white", bg="black", width=50, height=5)
    buton9.grid(padx=50, pady=25)
    return "buton9"
    return buton9


def buton10_func():
    buton10 = Button(text="Alperen TOKER", fg="white", bg="black", width=50, height=5)
    buton10.grid(padx=50, pady=25)
    return "buton10"
    return buton10


def buton11_func():
    buton11 = Button(text="Geri Dön", fg="white", bg="black", width=50, height=5)
    buton11.grid(padx=50, pady=25)
    return "buton11"
    return buton11


buton1_func()
buton5_func()
buton6_func()
buton2_func()

pencere.mainloop()