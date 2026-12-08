
from abc import ABC, abstractmethod


class ContactRepositoryInterface(ABC):

    @abstractmethod
    def add_contact(self, contact):
        pass

    @abstractmethod
    def get_all_contacts(self):
        pass

    @abstractmethod
    def get_contact(self, contact_id):
        pass

    @abstractmethod
    def update_contact(self, contact_id, contact):
        pass

    @abstractmethod
    def delete_contact(self, contact_id):
        pass

    @abstractmethod
    def search_contacts(self, keyword):
        pass
