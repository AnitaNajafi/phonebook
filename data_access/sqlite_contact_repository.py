
from data_access.contact_repository_interface import ContactRepositoryInterface
from database.connection import get_connection

class SQLiteContactRepository(ContactRepositoryInterface):
    
    # ذخیره مخاطب جدید
    def add_contact(self, contact):
        connection = get_connection()

        try:
            cursor = connection.execute("""
                INSERT INTO contacts (
                    first_name,
                    last_name,
                    phone_number,
                    alternative_phone,
                    email,
                    address,
                    description
                )
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                contact["first_name"],
                contact["last_name"],
                contact["phone_number"],
                contact["alternative_phone"],
                contact["email"],
                contact["address"],
                contact["description"]
            ))

            connection.commit()

            return cursor.lastrowid

        finally:
            connection.close()

    # دریافت همه مخاطبین
    def get_all_contacts(self):
        connection = get_connection()

        try:
            cursor = connection.execute(
                "SELECT * FROM contacts"
            )

            contacts = cursor.fetchall()

            return contacts

        finally:
            connection.close()


    # پیدا کردن مخاطب با آیدی
    def get_contact(self, contact_id):
        connection = get_connection()

        try:
            cursor = connection.execute(
                "SELECT * FROM contacts WHERE id = ?",
                (contact_id,)
            )

            contact = cursor.fetchone()

            return contact

        finally:
            connection.close()

    # ویرایش اطلاعات مخاطب 
    def update_contact(self, contact_id, contact):
        connection = get_connection()

        try:
            connection.execute("""
                UPDATE contacts
                SET
                    first_name = ?,
                    last_name = ?,
                    phone_number = ?,
                    alternative_phone = ?,
                    email = ?,
                    address = ?,
                    description = ?
                WHERE id = ?
            """, (
                contact["first_name"],
                contact["last_name"],
                contact["phone_number"],
                contact["alternative_phone"],
                contact["email"],
                contact["address"],
                contact["description"],
                contact_id
            ))

            connection.commit()

            return connection.total_changes > 0

        finally:
            connection.close()

    # حذف مخاطب 
    def delete_contact(self, contact_id):
        connection = get_connection()

        try:
            cursor = connection.execute(
                "DELETE FROM contacts WHERE id = ?",
                (contact_id,)
            )

            connection.commit()

            return cursor.rowcount > 0

        finally:
            connection.close()

    # جستجوی مخاطب

    def search_contacts(self, keyword):
        connection = get_connection()

        try:
            search_pattern = f"%{keyword}%"

            cursor = connection.execute("""
                SELECT * FROM contacts
                WHERE first_name LIKE ?
                   OR last_name LIKE ?
                   OR phone_number LIKE ?
            """, (
                search_pattern,
                search_pattern,
                search_pattern
            ))

            return cursor.fetchall()

        finally:
            connection.close()



