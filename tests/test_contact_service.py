from data_access.contact_repository_interface import ContactRepositoryInterface
from business.contact_service import ContactService
import unittest

class FakeContactRepository(ContactRepositoryInterface):

    def __init__(self):
        self.contacts = []
        self.next_id = 1

    def add_contact(self, contact):
        contact_id = self.next_id
        self.contacts.append((contact_id, contact["first_name"], None, contact["phone_number"]))
        self.next_id += 1
        return contact_id

    def get_all_contacts(self):
        return self.contacts

    def get_contact(self, contact_id):
        for contact in self.contacts:
            if contact[0] == contact_id:
                return contact
        return None

    def update_contact(self, contact_id, contact):
        for index, row in enumerate(self.contacts):
            if row[0] == contact_id:
                self.contacts[index] = (
                    contact_id,
                    contact["first_name"],
                    contact.get("last_name"),
                    contact["phone_number"]
                )
                return True

        return False

    def delete_contact(self, contact_id):
        for index, contact in enumerate(self.contacts):
            if contact[0] == contact_id:
                del self.contacts[index]
                return True

        return False

    def search_contacts(self, keyword):
        results = []

        for contact in self.contacts:
            if (
                keyword.lower() in str(contact[1]).lower()
                or keyword.lower() in str(contact[2]).lower()
                or keyword.lower() in str(contact[3]).lower()
            ):
                results.append(contact)

        return results


class TestContactService(unittest.TestCase):

    def setUp(self):
        repository = FakeContactRepository()
        self.service = ContactService(repository)

    
    # تست افزودن مخاطب با اطلاعات معتبر
    def test_add_contact_success(self):
        contact = {
            "first_name": "علی",
            "last_name": "محمدی",
            "phone_number": "09123456789",
            "email": "ali@example.com"
        }

        result = self.service.add_contact(contact)

        self.assertTrue(result["success"])
        self.assertEqual(result["data"], 1)

    
    # جلوگیری از افزودن مخاطب بدون نام
    
    def test_add_contact_without_name(self):
        
        contact = {
            "first_name": "",
            "last_name": "محمدی",
            "phone_number": "09123456789",
            "email": "ali@example.com"
        }

        result = self.service.add_contact(contact)

        self.assertFalse(result["success"])
        self.assertEqual(result["message"], "نام الزامی است.")

    # جلوگیری از افزودن مخاطب بدون شماره تلفن
    
    def test_add_contact_without_phone(self):
        
        contact = {
            "first_name": "علی",
            "last_name": "محمدی",
            "phone_number": "",
            "email": "ali@example.com"
        }

        result = self.service.add_contact(contact)

        self.assertFalse(result["success"])
        self.assertEqual(result["message"], "شماره تلفن الزامی است.")

    
    # جلوگیری از ثبت شماره تلفن تکراری

    def test_add_contact_with_duplicate_phone(self):
        first_contact = {
            "first_name": "علی",
            "last_name": "محمدی",
            "phone_number": "09123456789",
            "email": ""
        }

        second_contact = {
            "first_name": "سارا",
            "last_name": "موسوی",
            "phone_number": "09123456789",
            "email": ""
        }

        self.service.add_contact(first_contact)

        result = self.service.add_contact(second_contact)

        self.assertFalse(result["success"])
        self.assertEqual(result["message"], "این شماره تلفن قبلاً ثبت شده است.")

    # ویرایش موفق اطلاعات مخاطب

    def test_update_contact_success(self):
        contact = {
            "first_name": "علی",
            "last_name": "محمدی",
            "phone_number": "09123456789",
            "email": "ali@example.com"
        }

        result = self.service.add_contact(contact)
        contact_id = result["data"]

        updated_contact = {
            "first_name": "سارا",
            "last_name": "موسوی",
            "phone_number": "09111111111",
            "email": "sara@example.com"
        }

        result = self.service.update_contact(contact_id, updated_contact)

        self.assertTrue(result["success"])

        updated_data = self.service.get_contact(contact_id)

        self.assertEqual(updated_data[1], "سارا")
        self.assertEqual(updated_data[2], "موسوی")
        self.assertEqual(updated_data[3], "09111111111")

    # ویرایش مخاطب ناموجود

    def test_update_non_existing_contact(self):
        
        contact = {
            "first_name": "سارا",
            "last_name": "موسوی",
            "phone_number": "09111111111",
            "email": "sara@example.com"
        }

        result = self.service.update_contact(99, contact)

        self.assertFalse(result["success"])
        self.assertEqual(result["message"], "مخاطب موردنظر پیدا نشد.")

    # حذف موفق مخاطب

    def test_delete_contact_success(self):
        
        contact = {
            "first_name": "علی",
            "last_name": "محمدی",
            "phone_number": "09123456789",
            "email": "ali@example.com"
        }

        result = self.service.add_contact(contact)
        contact_id = result["data"]

        result = self.service.delete_contact(contact_id)

        self.assertTrue(result["success"])

        deleted_contact = self.service.get_contact(contact_id)

        self.assertIsNone(deleted_contact)

    # حذف مخاطب ناموجود
    
    def test_delete_non_existing_contact(self):
        result = self.service.delete_contact(99)

        self.assertFalse(result["success"])
        self.assertEqual(result["message"], "مخاطب موردنظر پیدا نشد.")

    # جستجوی مخاطب موجود
    
    def test_search_existing_contact(self):
        contact = {
            "first_name": "علی",
            "last_name": "رضایی",
            "phone_number": "09123456789",
            "email": "ali@example.com"
        }

        self.service.add_contact(contact)

        result = self.service.search_contacts("علی")

        self.assertTrue(result["success"])
        self.assertEqual(len(result["data"]), 1)
        self.assertEqual(result["data"][0][1], "علی")

    # جستجوی مخاطب ناموجود
    
    def test_search_non_existing_contact(self):
        result = self.service.search_contacts("رضا")

        self.assertFalse(result["success"])
        self.assertEqual(
            result["message"],
            "مخاطبی با مشخصات واردشده یافت نشد."
        )
        self.assertEqual(result["data"], [])

if __name__ == "__main__":
    unittest.main()