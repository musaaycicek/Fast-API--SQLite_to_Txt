import sqlite3
from typing import List,Optional

DB_FILE="notlar.db"


def init_db():
    conn=sqlite3.connect(DB_FILE)
    cursor=conn.cursor()

    cursor.execute(
     '''
      CREATE TABLE IF nots EXISTS(
       id INTEGER PRIAMRY KEY AUTOINCREMENT,
       baslik TEXT NOT NULL,
       icerik TEXT NOT NULL,
       kategorik TEXT,
       tarih TEXT NOT NULL
      )
     '''
    )

    conn.commit()
    conn.close()

def get_connect():
    conn=sqlite3.connect(DB_FILE)
    conn.row_factory=sqlite3.Row
    return conn

class NotlarDB:

    @staticmethod
    def add(baslik:str,icerik:str,kategorik:str,tarih:str):
        conn=get_connect()
        cursor=conn.cursor()

        cursor.execute(
            "INSERT INTO nots(baslik,icerik,kategorik,tarih) VALUES(?,?,?;?)",
            (baslik,icerik,kategorik,tarih)
        )

        conn.commit
        son_eklenen=cursor.lastrowid,
        conn.close()

        return son_eklenen

    @staticmethod 
    def tum_notlar_getir() ->List[dict]:
        conn=get_connect()
        cursor=conn.cursor()

        cursor.execute("SELECT * FROM nots ORDER BY tarih DESC")
        tum_notlar=cursor.fetchall()
        conn.close()

        return [dict(tm) for tm in tum_notlar]
    
    @staticmethod
    def id_ile_getir(mtn_id:int)->Optional[dict]:
        conn=get_connect()
        cursor=conn.cursor()

        cursor.execute(
            "SELECT * FROM notlar WHERE id=?",(mtn_id,)
        )

        id_gelen_not=cursor.fetchone()
        conn.close()

        return dict(id_gelen_not) if id_gelen_not else None
    
    @staticmethod
    def kategorik_ile_getir(kategorik:str) -> List[dict]:
        conn=get_connect()
        cursor=conn.cursor()

        cursor.execute("SELECT * FROM nots WHERE kategorik=?",(kategorik,))

        kategorik_gelen=cursor.fetchall()

        conn.close()

        return [dict(ktr) for ktr in kategorik_gelen]
    
    def delete(not_id:int) -> bool:
        conn=get_connect()
        cursor=conn.cursor()

        cursor.execute("DELETE FROM nots WHERE id=?",(not_id))
        silinen=cursor.rowcount()>0
        conn.close()
        
        
        return silinen


