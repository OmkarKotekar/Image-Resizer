import os
from tkinter import *
from tkinter.filedialog import askopenfilename, asksaveasfilename
import tkinter.messagebox as tmsg
from PIL import Image, ImageTk
import cv2


def openFile():
    global file
    file = askopenfilename(defaultextension=".jpg",
                           filetypes=[("All Files", "*.*"),
                                     ("Photos", "*.jpg")])
    if file == "":
        file = None
    else:
        root.title(os.path.basename(file))
        f = open(file, "r")
        f.close()


def developerInfo():
    print("Hi, I am Omkar Kotekar Developer Of this App")
    tmsg.showinfo("Developer Info", "Hi, I am Omkar Kotekar Developer Of this App")

def appInfo():
    print("This is Image Resizer app")
    tmsg.showinfo("App Info", "This is Image Resizer app. Used to resize your images")

def upload():
    global img
    f_types = [('Jpg Files', '*.jpg')]
    file = askopenfilename(filetypes=f_types)
    image = Image.open(f"{file}")
    photo = ImageTk.PhotoImage(image)

    varun_label = Label(image=photo)
    varun_label.pack()
    b2 = Button(image=img) # using Button 
    b2.grid(row=3,column=1)
    statusvar.set("Busy..")
    sbar.update()
    import time
    time.sleep(2)
    statusvar.set("Ready")

def resizer():
    source = file
    destination = F"{file}(resized).jpg"
    # scale_percent = int(sizevalue)
    scale_percent = 25

    src = cv2.imread(source, cv2.IMREAD_UNCHANGED)
    # cv2.imshow("title", src)

    width = int(src.shape[1]*scale_percent/100)
    height = int(src.shape[0]*scale_percent/100)

    dsize = (width, height)

    output = cv2.resize(src, dsize)

    cv2.imwrite(destination,output)
    cv2.waitKey(0)

def Exit():
    root.destroy()

if __name__ == "__main__":
    #initialization
    root = Tk()
    root.geometry("744x433")
    root.title("Image Resizer  --By Omkar Kotekar")
    
    # frame 1
    f1 = Frame(root, bg="wheat", borderwidth=6, relief=GROOVE)
    f1.pack(side=TOP, fill="x")

    # text in frame 1
    l = Label(f1, text="Image Resizer", bg="wheat", font="Helvetica 26 bold")
    l.pack( pady=14)

    # what size to resize to
    # size = Label(root, text="Enter reduced size in percentage")
    # sizevalue = Text(root, height = 5, width = 52)

    # sizeentry = sizevalue.get("1.0", "end-1c")
    # sizevalue.pack()

    # upload status(optional)
    statusvar = StringVar()
    statusvar.set("Ready")
    sbar = Label(root, textvariable=statusvar, relief=SUNKEN, anchor="w")
    sbar.pack(side=BOTTOM, fill=X)

    # upload button
    Button(root, text="Upload", command=openFile).pack()

    # frame 2
    f2 = Frame(root, bg="cyan", borderwidth=6, relief=GROOVE)
    f2.pack(fill="both")

    # resize button
    b1 = Button(f2, fg="red", text="Resize", font="TimesNewRoman 12 bold", command=resizer)
    b1.pack( padx=23)

    # main menu
    mainmenu = Menu(root)

    m1 = Menu(mainmenu, tearoff=0)
    m1.add_command(label="Open", command=openFile)
    m1.add_command(label="Exit", command=Exit)
    root.config(menu=mainmenu)
    mainmenu.add_cascade(label="File", menu=m1)

    m2 = Menu(mainmenu, tearoff=0)
    m2.add_command(label="Developer Info", command=developerInfo)
    m2.add_command(label="App Info", command=appInfo)
    root.config(menu=mainmenu)
    mainmenu.add_cascade(label="About Us", menu=m2)

    root.mainloop()