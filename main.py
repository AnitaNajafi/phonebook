from database.setup import initialize_database
from data_access.sqlite_contact_repository import SQLiteContactRepository
from business.contact_service import ContactService
from presentation.main_window import MainWindow

def main():
    initialize_database()
    repository = SQLiteContactRepository()
    contact_service = ContactService(repository)
    app = MainWindow(contact_service)
    app.mainloop()

if __name__ == "__main__":
    main()