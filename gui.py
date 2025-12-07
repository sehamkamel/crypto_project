import tkinter as tk
from tkinter import ttk
import random
from Algorithms.DES_keygen import des_key_generation, validate_des_key



# -------------------- Themes --------------------
# Define color schemes for Light and Dark modes (مخططات الألوان للوضع الفاتح والداكن)
LIGHT = {
    "PRIMARY": "#6200EE",
    "PRIMARY_DARK": "#3700B3",
    "SECONDARY": "#03DAC6",
    "BG": "#F5F5F5",
    "CARD": "#FFFFFF",
    "TEXT": "#333333",
    "ENTRY_BG": "#eeeeee",
    "BUTTON_BG": "#6200EE",
    "BUTTON_FG": "white",
    "SHADOW": "#999999"
}

DARK = {
    "PRIMARY": "#BB86FC",
    "PRIMARY_DARK": "#3700B3",
    "SECONDARY": "#03DAC6",
    "BG": "#121212",
    "CARD": "#1e1e1e",
    "TEXT": "#eeeeee",
    "ENTRY_BG": "#333333",
    "BUTTON_BG": "#BB86FC", # Light purple button background
    "BUTTON_FG": "black",
    "SHADOW": "#222222"
}

current_theme = LIGHT

root = tk.Tk()
root.title("🔐 Super Encrypt/Decrypt Wizard")
root.geometry("450x650")
root.configure(bg=current_theme["BG"])

# List to store all labels that need dynamic theme updates (قائمة لتحديث النصوص ديناميكيا)
theme_updatable_labels = []

# -------------------- AppBar --------------------
appbar = tk.Frame(root, bg=current_theme["PRIMARY"], height=60)
appbar.pack(fill="x")

title = tk.Label(appbar, text="Cryptography ",
                 bg=current_theme["PRIMARY"], fg="white",
                 font=("Roboto", 18, "bold"))
title.pack(pady=10)
theme_updatable_labels.append(title)

# -------------------- Capsule Button Function --------------------
def create_capsule_button(parent, text, command, small=False):
    # Dimensions of the button (أبعاد الزر)
    w = 150 if not small else 130
    h = 40 if not small else 35
    r = 20

    canvas = tk.Canvas(parent, width=w, height=h, bg=parent["bg"], highlightthickness=0)

    def draw_capsule():
        canvas.delete("all")
        bg = current_theme["BUTTON_BG"]
        fg = current_theme["BUTTON_FG"]
        canvas.config(bg=parent.cget('bg')) # Ensure canvas background updates

        # Determine border color based on theme (تحديد لون الحدود بناءً على الثيم)
        if current_theme == DARK:
            # Force border to black in DARK mode for high contrast (التعديل الذي طلبته)
            border_color = "black" 
        else:
            # In LIGHT mode, use a dark primary shade
            border_color = current_theme["PRIMARY_DARK"]

        # Fill the capsule shape (ملء شكل الكبسولة)
        canvas.create_oval(0, 0, h, h, fill=bg, outline="")
        canvas.create_oval(w - h, 0, w, h, fill=bg, outline="")
        canvas.create_rectangle(r, 0, w - r, h, fill=bg, outline="")

        # Draw the capsule border (رسم حدود الكبسولة)
        canvas.create_arc((0, 0, h, h), start=90, extent=180, style="arc",
                          outline=border_color, width=2)
        canvas.create_arc((w - h, 0, w, h), start=270, extent=180, style="arc",
                          outline=border_color, width=2)
        canvas.create_line(r, 0, w - r, 0, fill=border_color, width=2)
        canvas.create_line(r, h, w - r, h, fill=border_color, width=2)

        # Draw the text (رسم النص)
        canvas.create_text(
            w // 2, h // 2,
            text=text,
            fill=fg,
            font=("Roboto", 11, "bold")
        )

    draw_capsule()

    def on_click(event):
        command()

    canvas.bind("<Button-1>", on_click)

    # Store the drawing function for theme updates (تخزين دالة الرسم لتحديث الثيم)
    canvas.draw_capsule = draw_capsule

    return canvas

# -------------------- Toggle Theme --------------------
def toggle_theme():
    global current_theme
    current_theme = DARK if current_theme == LIGHT else LIGHT
    apply_theme()

# Toggle button (زر تبديل الثيم)
toggle_btn = create_capsule_button(appbar, "Toggle Theme", toggle_theme, small=True)
toggle_btn.pack(side="right", padx=15, pady=10)


# -------------------- Utility UI --------------------
def create_card(parent):
    # Card style frame (إطار بأسلوب البطاقة)
    frame = tk.Frame(parent, bg=current_theme["CARD"], bd=1, relief="flat", highlightbackground=current_theme["SHADOW"], highlightthickness=1)
    frame.pack(fill="x", padx=20, pady=10, ipady=10)
    return frame

def android_input(parent, label_text):
    # Label for the input field (تسمية حقل الإدخال)
    label = tk.Label(parent, text=label_text, bg=current_theme["CARD"], fg=current_theme["TEXT"],
                     font=("Roboto", 11, "bold"))
    label.pack(anchor="w", padx=15)
    
    # Entry field (حقل الإدخال)
    entry = tk.Entry(parent, bg=current_theme["ENTRY_BG"], fg=current_theme["TEXT"],
                     highlightthickness=1, relief="flat",
                     highlightbackground="#cccccc", highlightcolor=current_theme["PRIMARY"])
    entry.pack(fill="x", padx=15, pady=5, ipady=6)
    
    return label, entry # Return the label and the entry for later theme updates

# -------------------- UI Layout --------------------
card1 = create_card(root)
# Message Input (إدخال الرسالة)
text_label, text_input = android_input(card1, "Message")
theme_updatable_labels.append(text_label)

# Key Input (إدخال المفتاح)
key_label, key_input = android_input(card1, "Key")
theme_updatable_labels.append(key_label)

card2 = create_card(root)
method_label = tk.Label(card2, text="Encryption Method", bg=current_theme["CARD"],
                        fg=current_theme["TEXT"], font=("Roboto", 11, "bold"))
method_label.pack(anchor="w", padx=15)
theme_updatable_labels.append(method_label) 

# MODIFICATION: Updated the list of encryption methods
methods = ["Multiplicative", "One Time Pad", "Rail Fence", "RSA", "AES", "DES"]
method_var = tk.StringVar(value="AES") # Keeping AES as default since it's still available
method_menu = ttk.OptionMenu(card2, method_var, "AES", *methods)
method_menu.pack(fill="x", padx=15, pady=5)

def update_buttons(*args):
    result_box.delete(1.0, tk.END)
    key_input.delete(0, tk.END)
    method = method_var.get()

    if method == "DES":
        # ❌ Hide Message only
        text_label.pack_forget()
        text_input.pack_forget()

        # ✔️ Keep Key visible
        key_label.pack(anchor="w", padx=15)
        key_input.pack(fill="x", padx=15, pady=5, ipady=6)

        # ❌ Hide Encrypt/Decrypt
        encrypt_btn.pack_forget()
        decrypt_btn.pack_forget()

        # ✔️ Show Generate Button only
        generate_btn.pack(pady=10)

    else:
        # ✔️ Show Message + Key again
        text_label.pack(anchor="w", padx=15)
        text_input.pack(fill="x", padx=15, pady=5, ipady=6)
        key_label.pack(anchor="w", padx=15)
        key_input.pack(fill="x", padx=15, pady=5, ipady=6)

        # ✔️ Show Encrypt/Decrypt
        generate_btn.pack_forget()
        encrypt_btn.pack(pady=10)
        decrypt_btn.pack(pady=5)


method_var.trace("w", update_buttons)


card3 = create_card(root)
result_label = tk.Label(card3, text="Result", bg=current_theme["CARD"],
                        fg=current_theme["TEXT"], font=("Roboto", 11, "bold"))
result_label.pack(anchor="w", padx=15)
theme_updatable_labels.append(result_label) 

# Result Text Box (صندوق نص النتيجة)
result_box = tk.Text(card3, height=6, bg=current_theme["ENTRY_BG"],
                     fg=current_theme["TEXT"], relief="flat", bd=0, highlightthickness=1)
result_box.pack(fill="x", padx=15, pady=5)

# Frame for Encrypt/Decrypt buttons (إطار للأزرار)
card_buttons = tk.Frame(root, bg=current_theme["BG"])
card_buttons.pack(pady=20)

# Dummy Encrypt/Decrypt functions (دوال مؤقتة للتشفير وفك التشفير)
def encrypt_action():
    result_box.delete(1.0, tk.END)
    message = text_input.get()
    key = key_input.get()
    method = method_var.get()
    result_box.insert(tk.END, f"Encrypted using {method}:\n'{message}' with key '{key}'")

def decrypt_action():
    result_box.delete(1.0, tk.END)
    message = text_input.get()
    key = key_input.get()
    method = method_var.get()
    result_box.insert(tk.END, f"Decrypted using {method}:\n'{message}' with key '{key}'")

# Generate DES Key function
def generate_des_key():
    # مسح النتيجة القديمة
    result_box.delete(1.0, tk.END)
    
    # قراءة المفتاح من المستخدم
    user_key = key_input.get().strip()
    
    if not user_key:
        result_box.insert(tk.END, "⚠️ Please enter a key first!\n")
        return
    
    # التحقق من صحة المفتاح
    if validate_des_key(user_key) is None:
        result_box.insert(tk.END, "❌ Invalid key! Must be 16 hex digits or 64-bit binary.\n")
        key_input.delete(0, tk.END)  # مسح المفتاح الخاطئ من الإدخال
        return

    try:
        # توليد Round Keys
        round_keys = des_key_generation(user_key)
    except Exception as e:
        result_box.insert(tk.END, f"Error: {str(e)}\n")
        return

    # عرض النتائج
    result_box.insert(tk.END, "🔑 Round Keys:\n")
    for i, rk in enumerate(round_keys, start=1):
        result_box.insert(tk.END, f"Round {i}: {rk}\n")





# Capsule encrypt/decrypt buttons (أزرار التشفير وفك التشفير الكبسولية)
encrypt_btn = create_capsule_button(card_buttons, "Encrypt", encrypt_action)
decrypt_btn = create_capsule_button(card_buttons, "Decrypt", decrypt_action)

# Capsule button for DES key generation
generate_btn = create_capsule_button(card_buttons, "Generate Key", generate_des_key)
generate_btn.pack_forget()  # نخليه مخفي في البداية


encrypt_btn.pack(pady=10)
decrypt_btn.pack(pady=5)

# -------------------- Apply Theme --------------------
def apply_theme():
    # Update root and main containers (تحديث الإطار الرئيسي والحاويات)
    root.configure(bg=current_theme["BG"])
    appbar.config(bg=current_theme["PRIMARY"])
    card_buttons.config(bg=current_theme["BG"])

    # Redraw capsule buttons (إعادة رسم الأزرار الكبسولية بالثيم الجديد)
    toggle_btn.draw_capsule()
    encrypt_btn.draw_capsule()
    decrypt_btn.draw_capsule()

    # Update cards (تحديث البطاقات)
    for card in [card1, card2, card3]:
        card.config(bg=current_theme["CARD"], highlightbackground=current_theme["SHADOW"])


# Update all labels (تحديث جميع التسميات)
    for label in theme_updatable_labels:
        if label == title:
            label.config(bg=current_theme["PRIMARY"], fg="white")
        else:
            label.config(bg=current_theme["CARD"], fg=current_theme["TEXT"])

    # Update entries (تحديث حقول الإدخال)
    for entry in [text_input, key_input]:
        entry.config(bg=current_theme["ENTRY_BG"], fg=current_theme["TEXT"],
                     highlightcolor=current_theme["PRIMARY"])

    # Update result box (تحديث صندوق النتيجة)
    result_box.config(bg=current_theme["ENTRY_BG"], fg=current_theme["TEXT"],
                      highlightcolor=current_theme["PRIMARY"])

    # Update ttk OptionMenu style (تحديث أسلوب قائمة الاختيار)
    style = ttk.Style()
    style.theme_use('default')
    style.configure("TMenubutton",
                    background=current_theme["ENTRY_BG"],
                    foreground=current_theme["TEXT"],
                    fieldbackground=current_theme["ENTRY_BG"],
                    arrowcolor=current_theme["TEXT"],
                    bordercolor=current_theme["PRIMARY"])


apply_theme()
root.mainloop()