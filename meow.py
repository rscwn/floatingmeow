import tkinter as mreww
import random as mrowww
from PIL import Image as meowmrow, ImageTk as mrowmeow

meowmeowmeow = "meowwww.webp"

meow = mreww.Tk()
meow.title("Meow")

meow.wm_attributes("-topmost", True)
meow.wm_attributes("-alpha", 0.5)
meow.overrideredirect(1)


# meow meow

mroww = []
with meowmrow.open(meowmeowmeow) as meowwwwwww:
    try:
        while True:
            meowwmew = meowwwwwww.convert("RGBA")
            myoww = meowmrow.new("RGBA", meowwmew.size, "#010101")
            myoww = meowmrow.alpha_composite(myoww, meowwmew)
            
            miau = mrowmeow.PhotoImage(myoww)
            mroww.append(miau)

            meowwwwwww.seek(meowwwwwww.tell() + 1)
    except:
        # meow meow meow.
        pass

meoww = {
    "width": mroww[0].width(),
    "height": mroww[0].height()
}

meowww = mreww.Canvas(meow, width=meoww["width"], height=meoww["height"])
meowww.pack()
meowmyau = meowww.create_image(0, 0, anchor=mreww.NW, image=mroww[0])

meowwww = mrowww.randint(0, meow.winfo_screenwidth() - meoww["width"])
meowwwww = mrowww.randint(0, meow.winfo_screenheight() - meoww["height"])

meowwwwww = mrowww.choice([-1, 1]) * mrowww.randint(1, 5)
meowwwwwww = mrowww.choice([-1, 1]) * mrowww.randint(1, 5)

def meowmeow():
    global meowwww, meowwwww, meowwwwww, meowwwwwww
    meowwww += meowwwwww
    meowwwww += meowwwwwww

    # meoww meow meow meww
    if meowwww < 0 or meowwww > meow.winfo_screenwidth() - meoww["width"]:
        meowwwwww = -meowwwwww

    if meowwwww < 0 or meowwwww > meow.winfo_screenheight() - meoww["height"]:
        meowwwwwww = -meowwwwwww

    meow.geometry(f"{meoww['width']}x{meoww['height']}+{meowwww}+{meowwwww}")
    meow.overrideredirect(1)

    meow.after(16, meowmeow)

meowwwwwwww = 0
meowwwwwwwww = len(mroww)
def meowmeowmeow():
    global meowwwwwwww
    meowwwwwwww = (meowwwwwwww + 1) % meowwwwwwwww
    meowww.itemconfig(meowmyau, image=mroww[meowwwwwwww])    
    meow.after(100, meowmeowmeow)


meowmeow()
meowmeowmeow()
meow.mainloop()