import re
from data_access.contact_repository_interface import ContactRepositoryInterface

class ContactService:

    def __init__(self, repository: ContactRepositoryInterface):
        self.repository = repository

    
    def validate_contact(self, contact):
        first_name = str(contact.get("first_name") or "").strip()
        phone_number = str(contact.get("phone_number", "")).strip()
        email = str(contact.get("email") or "").strip()

        if not first_name:
            return "نام الزامی است."

        if not phone_number:
            return "شماره تلفن الزامی است."

        if not phone_number.isdigit():
            return "شماره تلفن باید فقط شامل ارقام باشد."

        if email and not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
            return "فرمت ایمیل معتبر نیست."
        
        contact["first_name"] = first_name
        contact["phone_number"] = phone_number
        contact["email"] = email
        
        return None


    def is_phone_duplicate(self, phone_number, exclude_id=None):
        
        contacts = self.repository.get_all_contacts()

        for contact in contacts:
            if contact[3] == phone_number and contact[0] != exclude_id:
                return True

        return False


    # اضافه کردن مخاطی جدید
    def add_contact(self, contact):
        
        error = self.validate_contact(contact)

        if error:
            return {
                "success": False,
                "message": error
            }

        if self.is_phone_duplicate(contact["phone_number"]):
            return {
                "success": False,
                "message": "این شماره تلفن قبلاً ثبت شده است."
            }

        contact_id = self.repository.add_contact(contact)

        return {
            "success": True,
            "message": "مخاطب با موفقیت اضافه شد.",
            "data": contact_id
        }

    # ویرایش اطلاعات مخاطب
    def update_contact(self, contact_id, contact):
        
        existing_contact = self.repository.get_contact(contact_id)

        if existing_contact is None:
            return {
                "success": False,
                "message": "مخاطب موردنظر پیدا نشد."
            }

        error = self.validate_contact(contact)

        if error:
            return {
                "success": False,
                "message": error
            }

        if self.is_phone_duplicate(contact["phone_number"], exclude_id=contact_id):
            return {
                "success": False,
                "message": "این شماره تلفن قبلاً برای مخاطب دیگری ثبت شده است."
            }

        updated = self.repository.update_contact(contact_id, contact)

        if updated:
            return {
                "success": True,
                "message": "اطلاعات مخاطب با موفقیت ویرایش شد."
            }

        return {
            "success": False,
            "message": "ویرایش مخاطب انجام نشد."
        }

    # حذف مخاطب
    def delete_contact(self, contact_id):
        
        existing_contact = self.repository.get_contact(contact_id)

        if existing_contact is None:
            return {
                "success": False,
                "message": "مخاطب موردنظر پیدا نشد."
            }

        deleted = self.repository.delete_contact(contact_id)

        if deleted:
            return {
                "success": True,
                "message": "مخاطب با موفقیت حذف شد."
            }

        return {
            "success": False,
            "message": "حذف مخاطب انجام نشد."
        }

    # جستجوی مخاطب
    def search_contacts(self, keyword):
        keyword = str(keyword or "").strip()

        if not keyword:
            return {
                "success": False,
                "message": "لطفاً نام، نام خانوادگی یا شماره تلفن را وارد کنید.",
                "data": []
            }

        contacts = self.repository.search_contacts(keyword)

        if not contacts:
            return {
                "success": False,
                "message": "مخاطبی با مشخصات واردشده یافت نشد.",
                "data": []
            }

        return {
            "success": True,
            "message": "نتایج جست‌وجو با موفقیت دریافت شدند.",
            "data": contacts
        }

    def get_all_contacts(self):
        return self.repository.get_all_contacts()

    def get_contact(self, contact_id):
        return self.repository.get_contact(contact_id)
    