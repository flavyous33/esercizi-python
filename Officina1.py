import sys
import re
import uuid
from datetime import datetime

#Tipi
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

class CAP(str):
	def __new__(cls, s:str):
		s=s.strip()
		if not re.fullmatch('\d{5}',s):
			raise ValueError("CAP non valido")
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
	__cap:CAP

	def __init__(self,via:str,civico:str,cap:str):
		self.__via=Via(via)
		self.__civico=Civico(civico)
		self.__cap=CAP(cap)

	def get_via(self):
		return self.__via
	def get_civico(self):
		return self.__civico
	def get_cap(self):
		return self.__cap

	def __hash__(self):
		return hash((self.get_via(), self.get_civico(), self.get_cap()))

	def __eq__(self, other:any):
		if not isinstance(other,type(self)) or hash(self)!=hash(other):
			return False
		return (self.get_via(),self.get_civico())==(other.get_via(),other.get_civico())

	def __str__(self):
		return f"{self.get_via()} {self.get_civico()}, ({self.get_cap()})"


#Classi

class Nazione:
	__uuid:uuid.UUID
	__nome:str

	__obj_by_uuid:dict[uuid.UUID,Nazione] = dict()
	__obj_by_nome:dict[str,Nazione] = dict()

	@classmethod
	def all_obj(cls):
		return cls.__obj_by_uuid.values()

	@classmethod
	def get_obj_by_uuid(cls, i:uuid.UUID):
		return cls.__obj_by_uuid[i]

	@classmethod
	def get_obj_by_nome(cls, nome:str):
		return cls.__obj_by_nome[nome]

	def __init__(self, i:uuid.UUID, nome:str):
		self.__uuid=i
		self.__nome=nome

		type(self).__obj_by_uuid[self.__uuid]=self
		type(self).__obj_by_nome[self.__nome]=self

	@classmethod
	def create(cls, nome:str):
		return cls(uuid.uuid4(), nome)

	@classmethod
	def create_from_dict(cls, i:uuid.UUID, obj:dict):
		return cls(i,obj['nome'])

	def get_uuid(self)->uuid.UUID:
		return self.__uuid
	def get_nome(self)->str:
		return self.__nome

	def __str__(self)->str:
		return f"{self.get_nome()} ({self.get_uuid()})"

	def to_json(self)->tuple[str,dict]:
		return (str(self.get_uuid()), {"nome":self.get_nome()})

class Regione:
	__uuid:uuid.UUID
	__nome:str

	__obj_by_uuid:dict[uuid.UUID,Regione] = dict()

	@classmethod
	def all_obj(cls):
		return cls.__obj_by_uuid.values()

	@classmethod
	def get_obj_by_uuid(cls, i:uuid.UUID):
		return cls.__obj_by_uuid[i]

	def __init__(self, i:uuid.UUID, nome:str):
		self.__uuid=i
		self.__nome=nome

		type(self).__obj_by_uuid[self.__uuid]=self

	@classmethod
	def create(cls, nome:str):
		return cls(uuid.uuid4(), nome)

	@classmethod
	def create_from_dict(cls, i:uuid.UUID, obj:dict):
		return cls(i,obj['nome'])

	def get_uuid(self)->uuid.UUID:
		return self.__uuid
	def get_nome(self)->str:
		return self.__nome

	def __str__(self)->str:
		return f"{self.get_nome()} ({self.get_uuid()})"

	def to_json(self)->tuple[str,dict]:
		return (str(self.get_uuid()), {"nome":self.get_nome()})

class Citta:
	__uuid:uuid.UUID
	__nome:str

	__obj_by_uuid:dict[uuid.UUID,Citta] = dict()

	@classmethod
	def all_obj(cls):
		return cls.__obj_by_uuid.values()

	@classmethod
	def get_obj_by_uuid(cls, i:uuid.UUID):
		return cls.__obj_by_uuid[i]

	def __init__(self, i:uuid.UUID, nome:str):
		self.__uuid=i
		self.__nome=nome

		type(self).__obj_by_uuid[self.__uuid]=self

	@classmethod
	def create(cls, nome:str):
		return cls(uuid.uuid4(), nome)

	@classmethod
	def create_from_dict(cls, i:uuid.UUID, obj:dict):
		return cls(i,obj['nome'])

	def get_uuid(self)->uuid.UUID:
		return self.__uuid
	def get_nome(self)->str:
		return self.__nome

	def __str__(self)->str:
		return f"{self.get_nome()} ({self.get_uuid()})"

	def to_json(self)->tuple[str,dict]:
		return (str(self.get_uuid()), {"nome":self.get_nome()})

class Persona:
	__uuid:uuid.UUID
	__nome:str
	__cognome:str
	__cf:CodiceFiscale
	__indirizzo:Indirizzo
	__telefono:Telefono

	__obj_by_uuid:dict[uuid.UUID,Persona] = dict()
	__obj_by_cf:dict[CodiceFiscale,Persona] = dict()

	@classmethod
	def all_obj(cls):
		return cls.__obj_by_uuid.values()

	@classmethod
	def get_obj_by_uuid(cls, i:uuid.UUID):
		return cls.__obj_by_uuid[i]

	@classmethod
	def get_obj_by_cf(cls, cf:CodiceFiscale):
		return cls.__obj_by_cf[cf]

	def __init__(self, i:uuid.UUID, nome:str, cognome:str, cf:CodiceFiscale, ind:Indirizzo, tel:Telefono):
		self.__uuid=i
		self.__nome=nome
		self.__cognome=cognome
		self.__cf=cf
		self.__indirizzo=ind
		self.__telefono=tel

		type(self).__obj_by_uuid[self.__uuid]=self
		type(self).__obj_by_cf[self.__cf]=self

	@classmethod
	def create(cls, nome:str, cognome:str, cf:CodiceFiscale, ind:Indirizzo, tel:Telefono):
		return cls(uuid.uuid4(),nome,cognome,cf,ind,tel)

	@classmethod
	def create_from_dict(cls, i:uuid.UUID, obj:dict):
		return cls(i,obj['nome'],obj['cognome'],obj['codice_fiscale'],obj['indirizzo'],obj['telefono'])

	def get_uuid(self)->uuid.UUID:
		return self.__uuid
	def get_nome(self)->str:
		return self.__nome
	def get_cognome(self)->str:
		return self.__cognome
	def get_cf(self)->str:
		return self.__cf
	def get_indirizzo(self)->str:
		return self.__indirizzo
	def get_telefono(self)->str:
		return self.__telefono

	def __str__(self)->str:
		return f"{self.get_cognome()} {self.get_nome()}:\n- C.F.:[{self.get_cf()}]\n- Telefono: {self.get_telefono()}\n- Indirizzo: {self.get_indirizzo()}"

	def to_json(self)->tuple[str,dict]:
		return (str(self.get_uuid()), {"nome":self.get_nome(),"cognome":self.get_cognome(),"codice_fiscale":self.get_cf(),"indirizzo":self.get_indirizzo(),"telefono":self.get_telefono()})

class Officina:
	__uuid:uuid.UUID
	__nome:str
	__indirizzo:Indirizzo
	__telefono:Telefono

	__obj_by_uuid:dict[uuid.UUID,Officina] = dict()

	@classmethod
	def all_obj(cls):
		return cls.__obj_by_uuid.values()

	@classmethod
	def get_obj_by_uuid(cls, i:uuid.UUID):
		return cls.__obj_by_uuid[i]

	def __init__(self, i:uuid.UUID, nome:str, ind:Indirizzo):
		self.__uuid=i
		self.__nome=nome
		self.__indirizzo=ind

		type(self).__obj_by_uuid[self.__uuid]=self

	@classmethod
	def create(cls, nome:str, ind:Indirizzo):
		return cls(uuid.uuid4(),nome,ind)

	@classmethod
	def create_from_dict(cls, i:uuid.UUID, obj:dict):
		return cls(i,obj['nome'],obj['indirizzo'])

	def get_uuid(self)->uuid.UUID:
		return self.__uuid
	def get_nome(self)->str:
		return self.__nome
	def get_indirizzo(self)->str:
		return self.__indirizzo

	def __str__(self)->str:
		return f"{self.get_nome()} | Indirizzo: {self.get_indirizzo()}"

	def to_json(self)->tuple[str,dict]:
		return (str(self.get_uuid()), {"nome":self.get_nome(),"indirizzo":self.get_indirizzo()})

	def get_n_dipendenti():
		return "Non ancora implementato"

class Riparazione:
	__uuid:uuid.UUID
	__codice:str
	__accettazione:datetime

	__obj_by_uuid:dict[uuid.UUID,Riparazione] = dict()
	__obj_by_codice:dict[str,Riparazione] = dict()

	@classmethod
	def all_obj(cls):
		return cls.__obj_by_uuid.values()

	@classmethod
	def get_obj_by_uuid(cls, i:uuid.UUID):
		return cls.__obj_by_uuid[i]

	@classmethod
	def get_obj_by_codice(cls, codice:str):
		return cls.__obj_by_codice[codice]

	def __init__(self, i:uuid.UUID, codice:str, acc:datetime):
		self.__uuid=i
		self.__codice=codice
		self.__accettazione=acc

		type(self).__obj_by_uuid[self.__uuid]=self
		type(self).__obj_by_codice[self.__codice]=self

	@classmethod
	def create(cls, codice:str, acc:datetime):
		return cls(uuid.uuid4(),codice,acc)

	@classmethod
	def create_from_dict(cls, i:uuid.UUID, obj:dict):
		return cls(i,obj['codice'],obj['accettazione'])

	def get_uuid(self)->uuid.UUID:
		return self.__uuid
	def get_codice(self)->str:
		return self.__codice
	def get_accettazione(self)->datetime:
		return self.__accettazione
	def get_accettazione_iso(self)->str:
		return self.__accettazione.isoformat()

	def __str__(self)->str:
		return f"Codice riparazione: {self.get_codice()} | Orario di accettazione: {self.get_accettazione_iso()}"

	def to_json(self)->tuple[str,dict]:
		return (str(self.get_uuid()), {"codice":self.get_codice(),"accettazione":self.get_accettazione_iso()})

class Veicolo:
	__uuid:uuid.UUID
	__targa:Targa
	__immatricolazione:int

	__obj_by_uuid:dict[uuid.UUID,Veicolo] = dict()
	__obj_by_targa:dict[Targa,Veicolo] = dict()

	@classmethod
	def all_obj(cls):
		return cls.__obj_by_uuid.values()

	@classmethod
	def get_obj_by_uuid(cls, i:uuid.UUID):
		return cls.__obj_by_uuid[i]

	@classmethod
	def get_obj_by_targa(cls, targa:str):
		return cls.__obj_by_targa[targa]

	def __init__(self, i:uuid.UUID, targa:Targa, imm:int):
		self.__uuid=i
		self.__targa=targa
		self.__immatricolazione=imm

		type(self).__obj_by_uuid[self.__uuid]=self
		type(self).__obj_by_targa[self.__targa]=self

	@classmethod
	def create(cls, targa:Targa, imm:int):
		return cls(uuid.uuid4(),targa,imm)

	@classmethod
	def create_from_dict(cls, i:uuid.UUID, obj:dict):
		return cls(i,obj['targa'],obj['immatricolazione'])

	def get_uuid(self)->uuid.UUID:
		return self.__uuid
	def get_targa(self)->str:
		return self.__targa
	def get_immatricolazione(self)->int:
		return self.__immatricolazione

	def __str__(self)->str:
		return f"Veicolo targato: {self.get_targa()} | Immatricolato nel: {self.get_immatricolazione()}"

	def to_json(self)->tuple[str,dict]:
		return (str(self.get_uuid()), {"targa":self.get_targa(),"immatricolazione":self.get_immatricolazione()})

class Modello:
	__uuid:uuid.UUID
	__nome:str

	__obj_by_uuid:dict[uuid.UUID,Modello] = dict()
	__obj_by_nome:dict[str,Modello] = dict()

	@classmethod
	def all_obj(cls):
		return cls.__obj_by_uuid.values()

	@classmethod
	def get_obj_by_uuid(cls, i:uuid.UUID):
		return cls.__obj_by_uuid[i]

	@classmethod
	def get_obj_by_nome(cls, nome:str):
		return cls.__obj_by_nome[nome]

	def __init__(self, i:uuid.UUID, nome:str):
		self.__uuid=i
		self.__nome=nome

		type(self).__obj_by_uuid[self.__uuid]=self
		type(self).__obj_by_nome[self.__nome]=self

	@classmethod
	def create(cls, nome:str):
		return cls(uuid.uuid4(), nome)

	@classmethod
	def create_from_dict(cls, i:uuid.UUID, obj:dict):
		return cls(i,obj['nome'])

	def get_uuid(self)->uuid.UUID:
		return self.__uuid
	def get_nome(self)->str:
		return self.__nome
		
	def __str__(self)->str:
		return f"Modello: {self.get_nome()}"

	def to_json(self)->tuple[str,dict]:
		return (str(self.get_uuid()), {"nome":self.get_nome()})

class TipoVeicolo:
	__uuid:uuid.UUID
	__nome:str

	__obj_by_uuid:dict[uuid.UUID,TipoVeicolo] = dict()
	__obj_by_nome:dict[str,TipoVeicolo] = dict()

	@classmethod
	def all_obj(cls):
		return cls.__obj_by_uuid.values()

	@classmethod
	def get_obj_by_uuid(cls, i:uuid.UUID):
		return cls.__obj_by_uuid[i]

	@classmethod
	def get_obj_by_nome(cls, nome:str):
		return cls.__obj_by_nome[nome]

	def __init__(self, i:uuid.UUID, nome:str):
		self.__uuid=i
		self.__nome=nome

		type(self).__obj_by_uuid[self.__uuid]=self
		type(self).__obj_by_nome[self.__nome]=self

	@classmethod
	def create(cls, nome:str):
		return cls(uuid.uuid4(), nome)

	@classmethod
	def create_from_dict(cls, i:uuid.UUID, obj:dict):
		return cls(i,obj['nome'])

	def get_uuid(self)->uuid.UUID:
		return self.__uuid
	def get_nome(self)->str:
		return self.__nome
		
	def __str__(self)->str:
		return f"Tipologia di veicolo: {self.get_nome()}"

	def to_json(self)->tuple[str,dict]:
		return (str(self.get_uuid()), {"nome":self.get_nome()})

class Marca:
	__uuid:uuid.UUID
	__nome:str

	__obj_by_uuid:dict[uuid.UUID,Marca] = dict()
	__obj_by_nome:dict[str,Marca] = dict()

	@classmethod
	def all_obj(cls):
		return cls.__obj_by_uuid.values()

	@classmethod
	def get_obj_by_uuid(cls, i:uuid.UUID):
		return cls.__obj_by_uuid[i]

	@classmethod
	def get_obj_by_nome(cls, nome:str):
		return cls.__obj_by_nome[nome]

	def __init__(self, i:uuid.UUID, nome:str):
		self.__uuid=i
		self.__nome=nome

		type(self).__obj_by_uuid[self.__uuid]=self
		type(self).__obj_by_nome[self.__nome]=self

	@classmethod
	def create(cls, nome:str):
		return cls(uuid.uuid4(), nome)

	@classmethod
	def create_from_dict(cls, i:uuid.UUID, obj:dict):
		return cls(i,obj['nome'])

	def get_uuid(self)->uuid.UUID:
		return self.__uuid
	def get_nome(self)->str:
		return self.__nome
		
	def __str__(self)->str:
		return f"Marca: {self.get_nome()}"

	def to_json(self)->tuple[str,dict]:
		return (str(self.get_uuid()), {"nome":self.get_nome()})

#Funzioni 'static'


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