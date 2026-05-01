from customtkinter import *
from PIL import Image

window = CTK()
window.geometry('400x400')
window.title('мое перше зображення в вікні')

img = Image.open('kitty.jpg')
img_ctk = CTkImage(light_image=img, size=(350, 200))

label = CTkLabel(window, text='', image=img_ctk)
label.pack(pady=10)

label = CTkLabel(window, text='', image=img_ctk)
label.pack(pady=10)

window.mainloop()