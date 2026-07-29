import sys
import re
import uuid
import datetime

#types
class IntGEZ(int):
	def __new__(cls, v:int):
		if v<0:
			raise ValueError("L'intero '{v}' non è >= 0")
		return super().__new__(cls,v)

class Targa(str):
	def __new__(cls, s:str):
		s=s.upper().replace(" ","")
		if not re.fullmatch('[A-Z]{2}[0-9]{3}[A-Z]{2}' and '[A-Z]{1,2}\s*\d{1,6}', s):
			raise ValueError("La targa inserita non è una targa valida in Italia")
		return super().__new__(cls,s)

class CodiceFiscale(str):
	def __new__(cls, s:str):
		s=s.strip().upper()
		if not re.fullmatch('[A-Z]{6}[0-9]{2}[A-Z]{1}[0-9]{2}[A-Z]{1}[0-9]{3}[A-Z]{1}',s):
			raise ValueError("Codice Fiscale non Valido")
		return super().__new__(cls,s)

class Telefono(str):
	def __new__(cls, s:str):
		s=s.replace(" ","")
		if not re.fullmatch('((00|\+)39)?\s?(\d{2,4})\s?(\d{6,8})',s):
			raise ValueError("Telefono non valido")
		return super().__new__(cls,s)

class Via(str):
	def __new__(cls, s:str):
		s=s.strip()
		return super().__new__(cls,s)

class Civico(str):
	def __new__(cls, s:str):
		s=s.strip()
		if not re.fullmatch('\d+[a-zA-Z0-9\s/.-]*',s):
			raise ValueError("Civico non valido")
		return super().__new__(cls,s)

class Indirizzo:
	__via:Via
	__civico:Civico

	def __init__(self,via:str,civico:str):
		if via is None:
			raise ValueError("La via non può essere None")
		if civico is None:
			raise ValueError("Il civico non può essere None")			
		self.__via=Via(via)
		self.__civico=Civico(civico)

	def get_via(self):
		return self.__via
	def get_civico(self):
		return self.__civico

	def __hash__(self):
		return hash((self.get_via(), self.get_civico())

	def __eq__(self, other:any):
		if not isinstance(other,type(self)) or hash(self)!=hash(other):
			return False
		return (self.get_via(),self.get_civico())==(other.get_via(),other.get_civico())

	def __str__(self):
		return f"{self.get_via()} {self.get_civico()}"

#class
class Persona:
	__cf:CodiceFiscale #<<imm>>
	__nome:str #<<imm>>
	__cognome:str #<<imm>>
	__indirizzo:Indirizzo
	__telefono:Telefono
	__nascita:datetime.date #[0..1] <<imm>> <<poss. noto alla nascita>>
	__is_cliente:bool
	__is_dipendente:bool
	__is_direttore:bool

	#da implementare quando faccio le associazioni
	__citta_pers:citta_pers
	__lavora:set[lavora]
	__dirige:set[dirige]
	__proprietario:set[proprietario]



	def cf(self):
		return self.__cf
	def nome(self):
		return self.__nome
	def cognome(self):
		return self.__cognome
	def indirizzo(self):
		return self.__indirizzo
	def telefono(self):
		return self.__telefono
	def nascita(self):
		return self.__nascita
	def is_cliente(self):
		return self.__is_cliente
	def is_dipendente(self):
		return self.__is_dipendente
	def is_direttore(self):
		return self.__is_direttore

	def __set_cf(self, cf:CodiceFiscale):
		self.__cf=cf
	def __set_nome(self, nome:str):
		self.__nome=nome
	def __set_cognome(self, cognome:str):
		self.__cognome=cognome
	def set_indirizzo(self, ind:Indirizzo):
		self.__indirizzo=ind
	def set_telefono(self, telefono:Telefono):
		self.__telefono=telefono
	def __set_nascita(self, nascita:datetime.date):
		self.__nascita=nascita
	

#UI
def ui():
	pass


#main
def main():

	load_all()
	ui()
	save_all()

if __name__ == "__main__":
	sys.exit(main())