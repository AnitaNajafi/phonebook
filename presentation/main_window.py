import customtkinter as ctk
from tkinter import messagebox


class MainWindow(ctk.CTk):
    def __init__(self, contact_service):
        super().__init__()
        self.service = contact_service
        self.selected_id = None
        self.contacts = []
        self.title("دفترچه تلفن")
        self.geometry("1080x700")
        self.minsize(850, 680)
        ctk.set_appearance_mode("light")
        ctk.set_default_color_theme("blue")
        self.configure(fg_color="#f3f6fb")
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)
        
        header = ctk.CTkFrame(
            self,
            fg_color="#172b4d", 
            corner_radius=18, 
            height=112)
        
        header.grid(
            row=0, column=0, 
            sticky="ew", 
            padx=22, 
            pady=(20, 16))
        
        header.grid_columnconfigure(0, weight=1)
        
        ctk.CTkLabel(
            header, 
            text="دفترچه تلفن",
            font=("Vazirmatn", 28, "bold"), 
            text_color="#ffffff", 
            anchor="e"
        ).grid(row=0, column=0, sticky="ew", padx=24, pady=19)

        
        body = ctk.CTkFrame(self, fg_color="transparent")
        body.grid(row=1, column=0, sticky="nsew", padx=22, pady=(0, 22))
        body.grid_columnconfigure(0, weight=3)
        body.grid_columnconfigure(1, weight=2)
        body.grid_rowconfigure(0, weight=1)

        self.list_panel = ctk.CTkFrame(
            body, 
            corner_radius=18, 
            fg_color="#ffffff", 
            border_width=2, 
            border_color="#e7edf5")
        
        self.list_panel.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
        self.list_panel.grid_columnconfigure(0, weight=1)
        self.list_panel.grid_rowconfigure(2, weight=1)
        
        list_head = ctk.CTkFrame(
            self.list_panel, 
            fg_color="transparent")
        list_head.grid(row=0, column=0, sticky="ew", padx=18, pady=(17, 8))
        list_head.grid_columnconfigure(0, weight=1)
        
        ctk.CTkLabel(
            list_head, 
            text="فهرست مخاطبین", 
            font=("Vazirmatn", 18, "bold"), 
            anchor="e", 
            text_color="#1c2b43"
        ).grid(row=0, column=1, padx=(0,8), sticky="e")
        
        self.count_label = ctk.CTkLabel(
            list_head, 
            text="۰ مخاطب", 
            font=("Vazirmatn", 11), 
            text_color="#64748b", 
            fg_color="#edf3fa", 
            corner_radius=9, padx=10, pady=5)
        
        self.count_label.grid(row=0, column=0, sticky="w")
        
        self.search_entry = ctk.CTkEntry(
            self.list_panel, 
            placeholder_text="جستجو براساس نام یا شماره تلفن", 
            justify="right", 
            font=("Vazirmatn", 12), 
            height=42,
            border_width=2, 
            corner_radius=12, 
            border_color="#dce5f0", 
            fg_color="#f8fafd")
        
        self.search_entry.grid(row=1, column=0, sticky="ew", padx=16, pady=(0, 10))
        self.search_entry.bind("<KeyRelease>", self.search)
        
        self.listbox = ctk.CTkScrollableFrame(
            self.list_panel, 
            fg_color="white", 
            scrollbar_button_color="#cbd7e6", 
            scrollbar_button_hover_color="#94a9c2")
        self.listbox.grid(row=2, column=0, sticky="nsew", padx=8, pady=4)

        # فرم سمت راست
        
        self.form = ctk.CTkScrollableFrame(
            body, 
            corner_radius=18, 
            fg_color="#ffffff", 
            border_width=2, 
            border_color="#e7edf5",
            scrollbar_button_color="#cbd7e6",
            scrollbar_button_hover_color="#94a9c2")
        self.form.grid(row=0, column=1, sticky="nsew", padx=(10, 0))
        self.form.grid_columnconfigure(0, weight=1)
        
        ctk.CTkLabel(
            self.form, 
            text="اطلاعات مخاطب", 
            font=("Vazirmatn", 18, "bold"), 
            anchor="e", 
            text_color="#1c2b43"
            ).grid(row=0, column=0, columnspan=2, sticky="ew", padx=16, pady=(0, 12))
        
        self.fields = {}
        
        self.form.grid_columnconfigure((0, 1), weight=1, uniform="form_fields")

        def add_field(key, label, row, column, columnspan=1):
            ctk.CTkLabel(
                self.form,
                text=label,
                font=("Vazirmatn", 14),
                anchor="e",
                text_color="#53647b"
            ).grid(row=row, column=column, columnspan=columnspan, sticky="ew", padx=10, pady=(5, 3))
            entry = ctk.CTkEntry(
                self.form,
                justify="right",
                font=("Vazirmatn", 14),
                height=40,
                corner_radius=11,
                border_color="#dce5f0",
                fg_color="#f8fafd")
            entry.grid(row=row + 1, column=column, columnspan=columnspan, sticky="ew", padx=10, pady=(0, 5))
            self.fields[key] = entry

        add_field("first_name", "نام", 1, 1)
        add_field("last_name", "نام خانوادگی", 1, 0)
        add_field("phone_number", "شماره تلفن", 3, 1)
        add_field("alternative_phone", "شماره تلفن جایگزین", 3, 0)
        add_field("email", "ایمیل", 5, 0, 2)
        add_field("address", "نشانی", 7, 0, 2)
        add_field("description", "توضیحات", 9, 0, 2)
        
        buttons = ctk.CTkFrame(
            self.form, 
            fg_color="transparent")
        buttons.grid(row=11, column=0, columnspan=2, sticky="ew", padx=14, pady=(12, 8))
        buttons.grid_columnconfigure((0, 1), weight=1)
        
        ctk.CTkButton(
            buttons, 
            text="افزودن مخاطب", 
            font=("Vazirmatn", 14, "bold"), 
            height=42, 
            corner_radius=11, 
            fg_color="#2878d0", 
            hover_color="#1d63b1", 
            command=self.add
        ).grid(row=0, column=0, sticky="ew", padx=4, pady=4)
        ctk.CTkButton(
            buttons, 
            text="ویرایش", 
            font=("Vazirmatn", 14, "bold"), 
            height=42, 
            corner_radius=11, 
            fg_color="#24966b",
            hover_color="#197653",
            text_color="#ffffff", 
            command=self.update
        ).grid(row=0, column=1, sticky="ew", padx=4, pady=4)
        ctk.CTkButton(
            buttons, 
            text="حذف", 
            fg_color="#d94b55",
            hover_color="#b93640",
            text_color="#ffffff", 
            height=40, 
            corner_radius=11, 
            font=("Vazirmatn", 14, "bold"), 
            command=self.delete
        ).grid(row=1, column=0, sticky="ew", padx=4, pady=4)
        ctk.CTkButton(
            buttons, 
            text="پاک‌کردن فرم", 
            fg_color="#e5ad35",
            hover_color="#c99120",
            text_color="#ffffff",
            height=40, 
            corner_radius=11, 
            font=("Vazirmatn", 14, "bold"), 
            command=self.clear
            ).grid(row=1, column=1, sticky="ew", padx=4, pady=4)
        self.refresh()

    
    # ساخت کارت های مخاطب
    def refresh(self, rows=None):
        self.contacts = list(self.service.get_all_contacts() if rows is None else rows)
        
        if hasattr(self, "count_label"):
            self.count_label.configure(text=f"{len(self.contacts)} مخاطب")
        
        for child in self.listbox.winfo_children():
            child.destroy()
        
        if not self.contacts:
            ctk.CTkLabel(
                self.listbox, 
                text="مخاطبی پیدا نشد", 
                font=("Vazirmatn", 14), 
                text_color="#78869a").pack(pady=18)
        
        for row in self.contacts:
            cid, first, last, phone, *_ = row
            is_selected = cid == self.selected_id
            card = ctk.CTkFrame(
                self.listbox, 
                fg_color="#eaf3ff" if is_selected else "#f6f8fb", 
                corner_radius=12, 
                border_width=1, 
                border_color="#c8def7" if is_selected else "#edf1f6")
            card.pack(fill="x", padx=5, pady=4)
            card.grid_columnconfigure(1, weight=1)
            ctk.CTkLabel(
                card, 
                text=f"{first or ''} {last or ''}".strip(), 
                anchor="e", 
                text_color="#263750", 
                font=("Vazirmatn", 14, "bold")
            ).grid(row=0, column=1, sticky="ew", padx=8, pady=(8, 0))
            ctk.CTkLabel(
                card, 
                text=phone or "بدون شماره", 
                anchor="e", 
                text_color="#718096", 
                font=("Vazirmatn", 12)
            ).grid(row=1, column=1, sticky="ew", padx=8, pady=(0, 8))
            card.bind("<Button-1>", lambda _event, contact_id=cid: self.select(contact_id))
            for child in card.winfo_children():
                child.bind("<Button-1>", lambda _event, contact_id=cid: self.select(contact_id))

    def select(self, contact_id):
        row = self.service.get_contact(contact_id)
        if row is None:
            messagebox.showerror("خطا", "مخاطب موردنظر پیدا نشد.", parent=self)
            self.refresh()
            return
        self.selected_id = contact_id
        self.refresh()
        values = {
            "first_name": row[1],
            "last_name": row[2],
            "phone_number": row[3],
            "alternative_phone": row[4],
            "email": row[5],
            "address": row[6],
            "description": row[7]
        }
        for key, entry in self.fields.items():
            entry.delete(0, "end")
            entry.insert(0, values.get(key) or "")
       
    def payload(self):
        payload = {key: entry.get().strip() for key, entry in self.fields.items()}
        return payload

    def add(self):
        result = self.service.add_contact(self.payload())
        self.show_result(result)

    def update(self):
        if self.selected_id is None:
            messagebox.showinfo("انتخاب مخاطب", "ابتدا یک مخاطب را از فهرست انتخاب کنید.", parent=self)
            return
        self.show_result(self.service.update_contact(self.selected_id, self.payload()))

    def delete(self):
        if self.selected_id is None:
            messagebox.showinfo("انتخاب مخاطب", "ابتدا یک مخاطب را از فهرست انتخاب کنید.", parent=self)
            return
        if messagebox.askyesno("تأیید حذف", "آیا از حذف این مخاطب مطمئن هستید؟", parent=self):
            self.show_result(self.service.delete_contact(self.selected_id))

    def search(self, _event=None):
        keyword = self.search_entry.get().strip()
        if not keyword:
            self.refresh()
            return
        result = self.service.search_contacts(keyword)
        self.refresh(result.get("data", []))

    def clear(self):
        self.selected_id = None
        for entry in self.fields.values():
            entry.delete(0, "end")

    def show_result(self, result):
        if result.get("success"):
            messagebox.showinfo("انجام شد", result.get("message", "عملیات با موفقیتتتتت انجام شد."), parent=self)
            self.clear()
            self.refresh()
        else:
            messagebox.showerror("خطا", result.get("message", "انجام عملیات ناموفق بود."), parent=self)
