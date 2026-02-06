# Simpan file ini dengan nama: pet.py

class Pet:
    # Constructor __init__
    def __init__(self, nama, jenis, umur):
        self.__nama = nama
        self.__jenis = jenis
        self.__umur = umur

    # Mutator methods (Setters)
    def set_nama(self, nama):
        self.__nama = nama

    def set_jenis(self, jenis):
        self.__jenis = jenis

    def set_umur(self, umur):
        self.__umur = umur

    # Accessor methods (Getters)
    def get_nama(self):
        return self.__nama

    def get_jenis(self):
        return self.__jenis

    def get_umur(self):
        return self.__umur