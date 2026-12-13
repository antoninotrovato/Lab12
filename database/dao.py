from database.DB_connect import DBConnect
from model.magazzino import Magazzino
from model.rotte import Rotte
class DAO:
    """
    Implementare tutte le funzioni necessarie a interrogare il database.
    """
    # TODO
    def get_magazzino(self):
        cnx = DBConnect.get_connection()
        lista_magazzini = []
        if cnx is not None:
            cursor = cnx.cursor(dictionary=True)
            query = "SELECT * FROM magazzino"
            cursor.execute(query)
            for magazzino in cursor:
                id = magazzino["id"]
                nome = magazzino["nome"]
                citta = magazzino["citta"]
                superficie = magazzino["superficie"]
                capienza = magazzino["capienza"]
                attivo = magazzino["attivo"]
                magazzino = Magazzino(id, nome, citta, superficie, capienza, attivo)
                lista_magazzini.append(magazzino)
            cursor.close()
            cnx.close()
        return lista_magazzini

    def get_rotte(self,anno):
        cnx = DBConnect.get_connection()
        lista_rotte = []
        if cnx is not None:
            cursor = cnx.cursor(dictionary=True)
            query = """SELECT DISTINCT id_magazzino1, id_magazzino2, distanza, tipo_strada
                           FROM rotta
                           WHERE anno <= %s"""
            cursor.execute(query, (anno,))
            for rotta in cursor:
                    id_magazzino1 = rotta["id_magazzino1"]
                    id_magazzino2 = rotta["id_magazzino2"]
                    distanza = rotta["distanza"]
                    tipo_strada = rotta["tipo_strada"]
                    rotta = Rotte(id_magazzino1, id_magazzino2,distanza, tipo_strada)
                    lista_rotte.append(rotta)
            cursor.close()
            cnx.close()
        return lista_rotte