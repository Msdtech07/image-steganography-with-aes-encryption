#import modules
from tkinter import *
import tkinter.filedialog
from tkinter import messagebox
from PIL import ImageTk
from PIL import Image
from io import BytesIO
import os
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes
import base64
from tkinter import simpledialog

class AESEncryption:
    def __init__(self):
        self.key = None
        self.iv = None
    
    def generate_key(self):
        """Generate a random 256-bit key and IV"""
        self.key = get_random_bytes(32)  # 256-bit key
        self.iv = get_random_bytes(16)   # 128-bit IV
        return base64.b64encode(self.key).decode('utf-8'), base64.b64encode(self.iv).decode('utf-8')
    
    def set_key(self, key_b64, iv_b64):
        """Set key and IV from base64 strings"""
        self.key = base64.b64decode(key_b64)
        self.iv = base64.b64decode(iv_b64)
    
    def encrypt(self, data):
        """Encrypt data using AES-CBC mode"""
        cipher = AES.new(self.key, AES.MODE_CBC, self.iv)
        ciphertext = cipher.encrypt(pad(data.encode('utf-8'), AES.block_size))
        return base64.b64encode(ciphertext).decode('utf-8')
    
    def decrypt(self, encrypted_data):
        """Decrypt data using AES-CBC mode"""
        cipher = AES.new(self.key, AES.MODE_CBC, self.iv)
        decrypted_data = unpad(cipher.decrypt(base64.b64decode(encrypted_data)), AES.block_size)
        return decrypted_data.decode('utf-8')

class IMG_Stegno:
    output_image_size = 0
    
    def __init__(self):
        self.encryption = AESEncryption()
        self.current_key = None
        self.current_iv = None
    
    #main frame or start page
    def main(self, root):
        root.title('ImageSteganography by Datashield project')
        root.geometry('500x600')
        root.resizable(width=False, height=False)
        root.config(bg="#8bf7ba")
        frame = Frame(root)
        frame.grid()
        
        title = Label(frame, text='Datasheild Image Steganography')
        title.config(font=('Times new roman', 25, 'bold'), bg="#f2ff00")
        title.grid(pady=10, row=0)

        encode = Button(frame, text="Encode", command=lambda: self.encode_frame1(frame), padx=14)
        encode.config(font=('Helvetica', 14), bg="#f80e31")
        encode.grid(pady=10, row=1)
        
        decode = Button(frame, text="Decode", command=lambda: self.decode_frame1(frame), padx=14)
        decode.config(font=('Helvetica', 14), bg="#ef1738")
        decode.grid(pady=10, row=2)

        root.grid_rowconfigure(0, weight=1)
        root.grid_columnconfigure(0, weight=1)

    #back function to loop back to main screen
    def back(self, frame):
        frame.destroy()
        self.main(root)
    
    #frame for encode page
    def encode_frame1(self, F):
        F.destroy()
        F2 = Frame(root, bg="#8bf7ba")
        label1 = Label(F2, text='Select the Image in which \nyou want to hide text :')
        label1.config(font=('Times new roman', 25, 'bold'), bg="#f9d60c")
        label1.grid(pady=20)

        button_bws = Button(F2, text='Select', command=lambda: self.encode_frame2(F2))
        button_bws.config(font=('Helvetica', 18), bg="#c9f074")
        button_bws.grid(pady=10)
        
        button_back = Button(F2, text='Cancel', command=lambda: self.back(F2))
        button_back.config(font=('Helvetica', 18), bg="#d2f156")
        button_back.grid(pady=15)
        
        F2.grid()

    #frame for decode page
    def decode_frame1(self, F):
        F.destroy()
        d_f2 = Frame(root, bg="#8bf7ba")
        label1 = Label(d_f2, text='Select Image with Hidden text:')
        label1.config(font=('Times new roman', 25, 'bold'), bg='#e3f4f1')
        label1.grid(pady=20)
        
        button_bws = Button(d_f2, text='Select', command=lambda: self.decode_frame2(d_f2))
        button_bws.config(font=('Helvetica', 18), bg='#e8c1c7')
        button_bws.grid(pady=10)
        
        button_back = Button(d_f2, text='Cancel', command=lambda: self.back(d_f2))
        button_back.config(font=('Helvetica', 18), bg='#e8c1c7')
        button_back.grid(pady=15)
        
        d_f2.grid()

    #function to encode image 
    def encode_frame2(self, e_F2):
        e_pg = Frame(root, bg="#8bf7ba")
        myfile = tkinter.filedialog.askopenfilename(filetypes=([('png', '*.png'), ('jpeg', '*.jpeg'), ('jpg', '*.jpg'), ('All Files', '*.*')]))
        if not myfile:
            messagebox.showerror("Error", "You have selected nothing!")
            self.back(e_F2)
            return
        
        my_img = Image.open(myfile)
        new_image = my_img.copy()
        new_image.thumbnail((300, 200))
        img = ImageTk.PhotoImage(new_image)
        
        label3 = Label(e_pg, text='Selected Image', bg="#8bf7ba")
        label3.config(font=('Helvetica', 14, 'bold'))
        label3.grid(pady=10)
        
        board = Label(e_pg, image=img, bg="#8bf7ba")
        board.image = img
        self.output_image_size = os.stat(myfile)
        self.o_image_w, self.o_image_h = my_img.size
        board.grid(pady=10)
        
        label2 = Label(e_pg, text='Enter the message', bg="#8bf7ba")
        label2.config(font=('Helvetica', 14, 'bold'))
        label2.grid(pady=10)
        
        text_a = Text(e_pg, width=50, height=10)
        text_a.grid(pady=10)
        
        # Create encode button
        encode_button = Button(e_pg, text='Encode', command=lambda: self.enc_fun(text_a, my_img, e_pg))
        encode_button.config(font=('Helvetica', 14), bg='#e8c1c7')
        encode_button.grid(pady=5)
        
        # Create back button
        button_back = Button(e_pg, text='Cancel', command=lambda: self.back(e_pg))
        button_back.config(font=('Helvetica', 14), bg='#e8c1c7')
        button_back.grid(pady=5)
        
        e_pg.grid()
        e_F2.destroy()
        
        # Ask if user wants encryption (after UI is set up)
        def check_encryption():
            use_encryption = messagebox.askyesno("Encryption", "Do you want to encrypt the message before hiding?")
            if use_encryption:
                # Generate encryption keys
                key_b64, iv_b64 = self.encryption.generate_key()
                self.current_key, self.current_iv = key_b64, iv_b64
                
                # Show key information to user
                key_info = f"SAVE THIS KEY FOR DECRYPTION:\nKey: {key_b64}\nIV: {iv_b64}"
                messagebox.showinfo("Encryption Key", key_info)
                
                # Add a note to the text area
                text_a.insert(END, "\n\n[This message will be encrypted before hiding]")
        
        # Ask about encryption after a short delay to ensure UI is rendered
        e_pg.after(100, check_encryption)

    #function to decode image 
    def decode_frame2(self, d_F2):
        d_F3 = Frame(root, bg="#8bf7ba")
        myfiles = tkinter.filedialog.askopenfilename(filetypes=([('png', '*.png'), ('jpeg', '*.jpeg'), ('jpg', '*.jpg'), ('All Files', '*.*')]))
        if not myfiles:
            messagebox.showerror("Error", "You have selected nothing!")
            self.back(d_F2)
            return
        
        my_img = Image.open(myfiles)
        new_image = my_img.copy()
        new_image.thumbnail((300, 200))
        img = ImageTk.PhotoImage(new_image)
        
        label4 = Label(d_F3, text='Selected Image :', bg="#8bf7ba")
        label4.config(font=('Helvetica', 14, 'bold'))
        label4.grid(pady=10)
        
        board = Label(d_F3, image=img, bg="#8bf7ba")
        board.image = img
        board.grid(pady=10)
        
        try:
            hidden_data = self.decode(my_img)
            
            # Check if the data is encrypted
            if hidden_data.startswith("ENCRYPTED:"):
                # Ask user if they want to decrypt
                want_decrypt = messagebox.askyesno("Decryption", "This message appears to be encrypted. Do you want to decrypt it?")
                
                if want_decrypt:
                    # Ask for decryption key and IV
                    key_b64 = simpledialog.askstring("Decryption Key", "Enter the encryption key:")
                    iv_b64 = simpledialog.askstring("IV", "Enter the IV:")
                    
                    if key_b64 and iv_b64:
                        try:
                            self.encryption.set_key(key_b64, iv_b64)
                            # Remove the "ENCRYPTED:" prefix before decrypting
                            encrypted_data = hidden_data[10:]
                            hidden_data = self.encryption.decrypt(encrypted_data)
                        except Exception as e:
                            messagebox.showerror("Decryption Error", f"Failed to decrypt: {str(e)}")
                            hidden_data = "Decryption failed. The key or IV might be incorrect.\n\nEncrypted content: " + hidden_data
                    else:
                        messagebox.showwarning("Decryption", "Key or IV not provided. Showing encrypted text.")
        except Exception as e:
            hidden_data = f"Error decoding message: {str(e)}"
        
        label2 = Label(d_F3, text='Hidden data is :', bg="#8bf7ba")
        label2.config(font=('Helvetica', 14, 'bold'))
        label2.grid(pady=10)
        
        text_a = Text(d_F3, width=50, height=10)
        text_a.insert(INSERT, hidden_data)
        text_a.configure(state='disabled')
        text_a.grid(pady=10)
        
        button_back = Button(d_F3, text='Back to Main', command=lambda: self.back(d_F3))
        button_back.config(font=('Helvetica', 14), bg='#e8c1c7')
        button_back.grid(pady=15)
        
        d_F3.grid()
        d_F2.destroy()

    #function to decode data
    def decode(self, image):
        image_data = iter(image.getdata())
        data = ''
        decoding = True

        while decoding:
            pixels = []
            # Get 3 pixels (9 values)
            for i in range(3):
                try:
                    pixel = next(image_data)
                    pixels.extend(pixel[:3])
                except StopIteration:
                    decoding = False
                    break
            
            if len(pixels) < 9:
                break
                
            binary_str = ''
            for i in pixels[:8]:
                if i % 2 == 0:
                    binary_str += '0'
                else:
                    binary_str += '1'

            data += chr(int(binary_str, 2))
            if pixels[-1] % 2 != 0:
                return data
                
        return data

    #function to generate data
    def generate_Data(self, data):
        new_data = []

        for i in data:
            new_data.append(format(ord(i), '08b'))
        return new_data

    #function to modify the pixels of image
    def modify_Pix(self, pix, data):
        dataList = self.generate_Data(data)
        dataLen = len(dataList)
        imgData = iter(pix)
        
        for i in range(dataLen):
            # Extracting 3 pixels at a time
            pixels = []
            for j in range(3):
                try:
                    pixel = next(imgData)
                    pixels.extend(pixel[:3])
                except StopIteration:
                    return
                    
            # Modify the pixels
            for j in range(0, 8):
                if (dataList[i][j] == '0') and (pixels[j] % 2 != 0):
                    pixels[j] -= 1
                elif (dataList[i][j] == '1') and (pixels[j] % 2 == 0):
                    pixels[j] -= 1
            
            # Last pixel of the set controls whether we stop
            if (i == dataLen - 1):
                if (pixels[-1] % 2 == 0):
                    pixels[-1] -= 1
            else:
                if (pixels[-1] % 2 != 0):
                    pixels[-1] -= 1

            # Yield the modified pixels
            yield tuple(pixels[0:3])
            yield tuple(pixels[3:6])
            yield tuple(pixels[6:9])
    
    #function to enter the data pixels in image
    def encode_enc(self, newImg, data):
        w = newImg.size[0]
        (x, y) = (0, 0)

        for pixel in self.modify_Pix(newImg.getdata(), data):
            # Putting modified pixels in the new image
            newImg.putpixel((x, y), pixel)
            if (x == w - 1):
                x = 0
                y += 1
            else:
                x += 1

    #function to enter hidden text
    def enc_fun(self, text_a, myImg, frame):
        data = text_a.get("1.0", "end-1c").strip()
        if (len(data) == 0):
            messagebox.showinfo("Alert", "Kindly enter text in TextBox")
            return
        
        # Encrypt the data if keys are available
        if self.current_key and self.current_iv:
            try:
                self.encryption.set_key(self.current_key, self.current_iv)
                data = "ENCRYPTED:" + self.encryption.encrypt(data)
            except Exception as e:
                messagebox.showerror("Encryption Error", f"Failed to encrypt: {str(e)}")
                return
        
        newImg = myImg.copy()
        self.encode_enc(newImg, data)
        
        save_path = tkinter.filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[('PNG', '*.png')],
            title="Save encoded image"
        )
        
        if save_path:
            try:
                newImg.save(save_path)
                messagebox.showinfo("Success", f"Encoding Successful\nFile saved as {os.path.basename(save_path)}")
                self.back(frame)
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save image: {str(e)}")

#GUI loop
root = Tk()
o = IMG_Stegno()
o.main(root)
root.mainloop()