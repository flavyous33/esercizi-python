import re
import uuid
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
		self.__nome=nome
		self.__uuid=uuid.uuid4()

		type(self).__obj_by_uuid[__uuid]=self
		type(self).__obj_by_nome[__nome]=self

	@classmethod
	def create(cls, nome:str):
		return cls(uuid.uuid4(), nome)

	@classmethod
	def create_from_dict(cls, i:uuid.UUID, obj:dict):
		return cls(i,obj['nome'])

	def get_nome(self)->str:
		return self.__nome
	def get_uuid(self)->uuid.UUID:
		return self.__uuid

	def __str__(self)->str:
		return f"{self.__nome} ({self.__uuid})"

	def to_json(self)->tuple[str,dict]:
		return (str(self.__uuid), {"nome":self.__nome})

#Funzioni 'static'


#UI