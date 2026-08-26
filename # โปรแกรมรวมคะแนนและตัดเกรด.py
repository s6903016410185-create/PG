import tkinter as tk
from tkinter import messagebox

# ==========================================
# Basic Computer Programming
# รวมคะแนน Midterm + Final และตัดเกรด
# นักศึกษา 20 คน
# ==========================================

# ข้อมูลเริ่มต้น
students = [
    ["นักศึกษา 1", 35, 45],
    ["นักศึกษา 2", 30, 40],
    ["นักศึกษา 3", 38, 55],
    ["นักศึกษา 4", 32, 42],
    ["นักศึกษา 5", 25, 35],
    ["นักศึกษา 6", 36, 50],
    ["นักศึกษา 7", 28, 38],
    ["นักศึกษา 8", 40, 58],
    ["นักศึกษา 9", 31, 44],
    ["นักศึกษา 10", 27, 40],
    ["นักศึกษา 11", 34, 48],
    ["นักศึกษา 12", 29, 36],
    ["นักศึกษา 13", 37, 54],
    ["นักศึกษา 14", 24, 30],
    ["นักศึกษา 15", 33, 45],
    ["นักศึกษา 16", 20, 28],
    ["นักศึกษา 17", 39, 57],
    ["นักศึกษา 18", 26, 34],
    ["นักศึกษา 19", 35, 52],
    ["นักศึกษา 20", 22, 25]
]

# ==========================================
# ฟังก์ชันตัดเกรด
# ==========================================

def calculate_grade(score):

    if score >= 80:
        return "A"
    elif score >= 75:
        return "B+"
    elif score >= 70:
        return "B"
    elif score >= 65:
        return "C+"
    elif score >= 60:
        return "C"
    elif score >= 55:
        return "D+"
    elif score >= 50:
        return "D"
    else:
        return "F"


# ==========================================
# ฟังก์ชันคำนวณคะแนน
# ==========================================

def calculate():

    for i in range(20):

        try:
            midterm = float(midterm_entries[i].get())
            final = float(final_entries[i].get())

            # ตรวจสอบคะแนน
            if midterm < 0 or midterm > 40:
                messagebox.showerror(
                    "คะแนนไม่ถูกต้อง",
                    f"นักศึกษา {i + 1}\n"
                    "Midterm ต้องอยู่ระหว่าง 0 - 40 คะแนน"
                )
                return

            if final < 0 or final > 60:
                messagebox.showerror(
                    "คะแนนไม่ถูกต้อง",
                    f"นักศึกษา {i + 1}\n"
                    "Final ต้องอยู่ระหว่าง 0 - 60 คะแนน"
                )
                return

            # รวมคะแนน
            total = midterm + final

            # ตัดเกรด
            grade = calculate_grade(total)

            # แสดงคะแนนรวม
            total_entries[i].config(state="normal")
            total_entries[i].delete(0, tk.END)
            total_entries[i].insert(0, f"{total:.2f}")
            total_entries[i].config(state="readonly")

            # แสดงเกรด
            grade_labels[i].config(
                text=grade
            )

        except ValueError:
            messagebox.showerror(
                "ข้อมูลไม่ถูกต้อง",
                f"กรุณากรอกคะแนนเป็นตัวเลข\nนักศึกษา {i + 1}"
            )
            return


# ==========================================
# ฟังก์ชันล้างคะแนนรวมและเกรด
# ==========================================

def clear_result():

    for i in range(20):

        total_entries[i].config(state="normal")
        total_entries[i].delete(0, tk.END)
        total_entries[i].config(state="readonly")

        grade_labels[i].config(text="-")


# ==========================================
# สร้างหน้าต่าง GUI
# ==========================================

window = tk.Tk()

window.title("Basic Computer Programming - Grade Calculator")
window.geometry("850x720")

# หัวข้อ
title = tk.Label(
    window,
    text="Basic Computer Programming",
    font=("Arial", 22, "bold")
)

title.pack(pady=(15, 5))

subtitle = tk.Label(
    window,
    text="ระบบรวมคะแนน Midterm + Final และตัดเกรด",
    font=("Arial", 13)
)

subtitle.pack(pady=(0, 10))


# ==========================================
# ตาราง
# ==========================================

table_frame = tk.Frame(window)
table_frame.pack()

headers = [
    ("ลำดับ", 8),
    ("นักศึกษา", 18),
    ("Midterm / 40", 15),
    ("Final / 60", 15),
    ("รวม / 100", 15),
    ("เกรด", 10)
]

for col, (text, width) in enumerate(headers):

    label = tk.Label(
        table_frame,
        text=text,
        font=("Arial", 11, "bold"),
        width=width,
        relief="ridge",
        borderwidth=1,
        pady=8
    )

    label.grid(row=0, column=col, sticky="nsew")


# ==========================================
# สร้างช่องคะแนน 20 คน
# ==========================================

midterm_entries = []
final_entries = []
total_entries = []
grade_labels = []

for i in range(20):

    # ลำดับ
    tk.Label(
        table_frame,
        text=i + 1,
        width=8,
        relief="ridge",
        borderwidth=1
    ).grid(row=i + 1, column=0, sticky="nsew")

    # ชื่อนักศึกษา
    tk.Label(
        table_frame,
        text=students[i][0],
        width=18,
        relief="ridge",
        borderwidth=1
    ).grid(row=i + 1, column=1, sticky="nsew")

    # Midterm
    midterm_entry = tk.Entry(
        table_frame,
        width=15,
        justify="center"
    )

    midterm_entry.insert(0, students[i][1])

    midterm_entry.grid(
        row=i + 1,
        column=2,
        sticky="nsew"
    )

    midterm_entries.append(midterm_entry)

    # Final
    final_entry = tk.Entry(
        table_frame,
        width=15,
        justify="center"
    )

    final_entry.insert(0, students[i][2])

    final_entry.grid(
        row=i + 1,
        column=3,
        sticky="nsew"
    )

    final_entries.append(final_entry)

    # คะแนนรวม
    total_entry = tk.Entry(
        table_frame,
        width=15,
        justify="center",
        state="readonly"
    )

    total_entry.grid(
        row=i + 1,
        column=4,
        sticky="nsew"
    )

    total_entries.append(total_entry)

    # เกรด
    grade_label = tk.Label(
        table_frame,
        text="-",
        width=10,
        font=("Arial", 11, "bold"),
        relief="ridge",
        borderwidth=1
    )

    grade_label.grid(
        row=i + 1,
        column=5,
        sticky="nsew"
    )

    grade_labels.append(grade_label)


# ==========================================
# ปุ่ม
# ==========================================

button_frame = tk.Frame(window)
button_frame.pack(pady=15)

calculate_button = tk.Button(
    button_frame,
    text="คำนวณคะแนนและตัดเกรด",
    font=("Arial", 12, "bold"),
    padx=20,
    pady=8,
    command=calculate
)

calculate_button.grid(row=0, column=0, padx=10)

clear_button = tk.Button(
    button_frame,
    text="ล้างผลลัพธ์",
    font=("Arial", 12),
    padx=20,
    pady=8,
    command=clear_result
)

clear_button.grid(row=0, column=1, padx=10)


# ==========================================
# เกณฑ์การตัดเกรด
# ==========================================

grade_text = (
    "เกณฑ์: A ≥ 80 | B+ ≥ 75 | B ≥ 70 | C+ ≥ 65 | "
    "C ≥ 60 | D+ ≥ 55 | D ≥ 50 | F < 50"
)

tk.Label(
    window,
    text=grade_text,
    font=("Arial", 10)
).pack(pady=5)

tk.Label(
    window,
    text="สามารถแก้ไขคะแนน Midterm และ Final ในช่องตารางได้",
    font=("Arial", 10)
).pack()


# ==========================================
# เริ่มโปรแกรม
# ==========================================

window.mainloop()