import sys
import re
import uuid
import datetime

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
		if via is None:
			raise ValueError("La via non può essere None")
		if civico is None:
			raise ValueError("Il civico non può essere None")
		if cap is None:
			raise ValueError("Il CAP non può essere None")			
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
	__nome:str # <<imm>> {id}
	__regex_targa:set[str] # [1..*]

	__obj_by_uuid:dict[uuid.UUID,Nazione] = dict()
	__obj_by_nome:dict[str,Nazione] = dict()

	@classmethod
	def all_obj(cls)->set[Self]:
		return set(cls.__obj_by_uuid.values())

	@classmethod
	def get_obj_by_uuid(cls, i:uuid.UUID):
		return cls.__obj_by_uuid[i]

	@classmethod
	def get_obj_by_nome(cls, nome:str):
		return cls.__obj_by_nome[nome]

	def get_uuid(self)->uuid.UUID:
		return self.__uuid

	def get_nome(self)->str:
		return self.__nome

	def get_regex_targa(self)->frozenset[str]:
		return frozenset(self.__regex_targa)

	#mancano i set (prendili da teams)
	def __set_nome(self, n:str):
		if n is None:
			raise ValueError(f"nome non può essere None")
		if not isinstance(n, str):
			raise ValueError(f"nome essere una str")
		
		if n in type(self).__objects_by_name:
			raise ValueError(f"Il nome {n} è già assegnato")

		if self.nome():
			del type(self).__objects_by_name[self.nome()]

		self.__nome = n
		type(self).__objects_by_name[n] = self

	def add_regex_targa(self, re:str):
		if re is None or len(re) == 0:
			raise ValueError(f"regex_targa non può avere elementi None o vuoti")
		if not isinstance(re, str):
			raise ValueError(f"regex_targa deve avere elementi di tipo str")

		self.__regex_targa.add(re)

	def remove_regex_targa(self, re:str):
		if len(self.__regex_targa) == 1: # implementa [1..*]
			raise ValueError(f"L'oggetto {self} ha un solo valore per regex_targa")
		self.__regex_targa.remove(re)

	def __str__(self)->str:
		return f"{self.get_nome()}"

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
	__cf:CodiceFiscale
	__nome:str
	__cognome:str
	__indirizzo:Indirizzo
	__citta:Citta
	__telefono:Telefono
	__nascita: datetime.date|None # <<imm>> <<poss. noto alla nascita>>
	__is_cliente:bool
	__is_dipendente:bool
	__is_direttore:bool

	__obj_by_uuid:dict[uuid.UUID,Persona] = dict()
	__obj_by_cf:dict[CodiceFiscale,Persona] = dict()

	@classmethod
	def all_obj(cls)->frozenset[Persona]:
		return set(cls.__obj_by_uuid.values())

	@classmethod
	def get_obj_by_uuid(cls, i:uuid.UUID):
		return cls.__obj_by_uuid[i]

	@classmethod
	def get_obj_by_cf(cls, cf:CodiceFiscale):
		return cls.__obj_by_cf[cf]

	def get_uuid(self)->uuid.UUID:
		return self.__uuid
	def get_nome(self)->str:
		return self.__nome
	def get_cognome(self)->str:
		return self.__cognome
	def get_cf(self)->str:
		return self.__cf
	def get_indirizzo(self)->Indirizzo:
		return self.__indirizzo
	def get_citta(self)->Citta:
		return self.__citta
	def get_telefono(self)->str:
		return self.__telefono
	def get_nascita(self)->datetime.date:
		return self.__nascita
	def is_cliente(self)->bool:
		return self.__is_cliente
	def is_dipendente(self)->bool:
		return self.__is_dipendente
	def is_direttore(self)->bool:
		return self.__is_direttore


	def __set_cf(v:CodiceFiscale):
		if v is None:
			raise ValueError(f"v non può essere None")
		if not isinstance(v, CodiceFiscale):
			raise ValueError(f"v deve essere una istanza di CodiceFiscale")
		self.__cf = v

	def __set_nome(v:str):
		if v is None:
			raise ValueError(f"v non può essere None")
		if not isinstance(v, str):
			raise ValueError(f"v deve essere una istanza di str")
		self.__nome = v

	def __set_cognome(v:str):
		if v is None:
			raise ValueError(f"v non può essere None")
		if not isinstance(v, str):
			raise ValueError(f"v deve essere una istanza di str")
		self.__cognome = v

	def set_indirizzo(self, i:Indirizzo, c:Citta):
		if i is None:
			raise ValueError(f"i non può essere None")
		if not isinstance(i, Indirizzo):
			raise ValueError(f"i deve essere una istanza di Indirizzo")
		if c is None:
			raise ValueError(f"c non può essere None")
		if not isinstance(c, Citta):
			raise ValueError(f"c deve essere una istanza di Citta")
		self.__indirizzo = i
		self.__citta = c

	def set_telefono(self, t:Telefono)

	def set_direttore(self, v:datetime.date):		
		if v is None:
			raise ValueError("v non può essere None")
		if not isinstance(v, datetime.date):
			raise ValueError(f"v deve essere una istanza di date")
		
		self.__is_direttore = True
		self.__nascita = v

		# [V.Persona.nascita_sse_direttore]
		# Per ogni p:Persona, deve essere:
		# 	- p.nascita ha un valore se e solo se p.is_direttore = TRUE
		assert (self.__nascita is not None) == (self.is_direttore == True)

	def reset_direttore(self):
		if not self.is_dipendente() and not self.is_cliente():
			raise ValueError(f"Non puoi eliminare il ruolo di direttore della persona {self}")

		self.__is_direttore = False
		self.__nascita = None


		# [V.Persona.complete]
		# Per ogni p:Persona, deve essere:
		# 	p.is_cliente = TRUE or p.is_direttore = TRUE or p.is_dipendente = TRUE
		assert (self.is_cliente() or self.is_direttore() or self.is_dipendente())

		# [V.Persona.nascita_sse_direttore]
		# Per ogni p:Persona, deve essere:
		# 	- p.nascita ha un valore se e solo se p.is_direttore = TRUE
		assert (self.nascita() is not None) == (self.is_direttore())


	def set_is_cliente(self, v:bool):
		if v is None:
			raise ValueError("v non può essere None")
		if not isinstance(v, bool):
			raise ValueError("v deve essere bool")


		if not v and not self.is_direttore() and not self.is_dipendente():
			raise ValueError(f"Non puoi togliere la caratteristica di cliente a {self}")

		self.__is_cliente = v	

		# [V.Persona.complete]
		# Per ogni p:Persona, deve essere:
		# 	p.is_cliente = TRUE or p.is_direttore = TRUE or p.is_dipendente = TRUE
		assert (self.is_cliente() or self.is_direttore() or self.is_dipendente())	

	def set_is_dipendente(self, v:bool):
		if v is None:
			raise ValueError("v non può essere None")
		if not isinstance(v, bool):
			raise ValueError("v deve essere bool")

		if not v and not self.is_direttore() and not self.is_cliente():
			raise ValueError(f"Non puoi togliere la caratteristica di dipendente a {self}")

		self.__is_dipendente = v

		# [V.Persona.complete]
		# Per ogni p:Persona, deve essere:
		# 	p.is_cliente = TRUE or p.is_direttore = TRUE or p.is_dipendente = TRUE
		assert (self.is_cliente() or self.is_direttore() or self.is_dipendente())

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

	def __str__(self)->str:
		return f"{self.get_cognome()} {self.get_nome()}:\n- C.F.:[{self.get_cf()}]\n- Telefono: {self.get_telefono()}\n- Indirizzo: {self.get_indirizzo()}"

	def to_json(self)->tuple[str,dict]:
		return (str(self.get_uuid()), {"nome":self.get_nome(),"cognome":self.get_cognome(),"codice_fiscale":self.get_cf(),"indirizzo":self.get_indirizzo(),"telefono":self.get_telefono()})

class Officina:
	__uuid:uuid.UUID
	__nome:str
	__indirizzo:Indirizzo
	__telefono:Telefono
	__dirige:Persona #Persona.is_direttore==True

	__obj_by_nome:dict[str,Officina] = dict()
	__obj_by_uuid:dict[uuid.UUID,Officina] = dict()

	@classmethod
	def all_obj(cls)->set[self]:
		return set(cls.__obj_by_uuid.values())

	@classmethod
	def get_obj_by_uuid(cls, i:uuid.UUID):
		return cls.__obj_by_uuid[i]

	@classmethod
	def get_obj_by_nome(cls, n:str):
		return cls.__obj_by_nome[n]

	def get_uuid(self)->uuid.UUID:
		return self.__uuid
	def get_nome(self)->str:
		return self.__nome
	def get_indirizzo(self)->str:
		return self.__indirizzo
	def get_dirige(self)->Persona:
		return self.__dirige

	def __set_nome(self, n:str):
		if n is None or n == "":
			raise ValueError("n non può essere None nè vuoto")
		if not isinstance(n,str):
			raise ValueError("n deve essere di tipo str")
		self.__nome=n

	def set_indirizzo(self, i:Indirizzo, c:Citta):
		pass

	def set_telefono(self, t:Telefono):
		pass

	def set_dirige(self, dire:Persona):
		if dire is None:
			raise ValueError("dire non può essere None")
		if not isinstance(dire,Persona):
			raise ValueError("dire deve essere di tipo Persona")
		if dire.is_direttore()!=True:
			raise ValueError("La persona scelta non è un direttore")
		self.__dirige=dire

		type(self).__obj_by_uuid[self.__uuid]=self
		type(self).__obj_by_nome[self.__nome]=self


	def __init__(self, i:uuid.UUID, nome:str, ind:Indirizzo, c:Citta, tel:Telefono , dire:Persona):
		self.__uuid=i
		__set_nome(nome)
		self.__indirizzo=ind
		set_telefono(tel)
		set_dirige(dire)

	@classmethod
	def create(cls, nome:str, ind:Indirizzo, c:Citta, tel:Telefono , dire:Persona):
		return cls(uuid.uuid4(),nome,ind)

	@classmethod
	def create_from_dict(cls, i:uuid.UUID, obj:dict):
		return cls(i,obj['nome'],obj['indirizzo'])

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