from __future__ import annotations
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

	def via(self):
		return self.__via
	def civico(self):
		return self.__civico

	def __hash__(self):
		return hash((self.via(), self.civico()))

	def __eq__(self, other:any):
		if not isinstance(other,type(self)) or hash(self)!=hash(other):
			return False
		return (self.via(),self.civico())==(other.via(),other.civico())

	def __str__(self):
		return f"{self.via()} {self.civico()}"

#associazioni
class citta_pers:
	__citta:Citta
	__persona:Persona

	__is_valid:bool

	def citta(self):
		if not self.__is_valid:
			raise Exception("{self} è un collegamento non valido")
		return self.__citta
	def persona(self):
		if not self.__is_valid:
			raise Exception("{self} è un collegamento non valido")
		return self.__persona
	def is_valid(self):
		return self.__is_valid

	def __new__(cls,c:Citta,p:Persona):
		if not c or type(c)!=Citta:
			raise ValueError(f"{c} non è una Citta")
		if not p or type(p)!=Persona:
			raise ValueError(f"{p} non è una Persona")
		return super().__new__(cls)

	def __init__(self,c:Citta,p:Persona):
		self.__citta=c
		self.__persona=p
		self.__is_valid=True

	def __hash__(self):
		return hash((self.__citta,self.__persona))

	def __eq__(self, o:any):
		if not isinstance(o,type(self)) or hash(self)!=hash(o):
			return False
		return (self.__citta,self.__persona)==(o.citta(),o.persona())

	@classmethod
	def _create(cls,c:Citta,p:Persona):
		l=cls(c,p)
		c._add_citta_pers(l)
		p._add_citta_pers(l)

	@classmethod
	def _remove(cls, l:citta_pers):
		l.citta()._remove_citta_pers(l)
		l.persona()._remove_citta_pers(l)
		l.__is_valid=False
		l.__citta=None
		l.__persona=None

class citta_naz:
	__citta:Citta
	__nazione:Nazione

	__is_valid:bool

	def citta(self):
		if not self.__is_valid:
			raise Exception("{self} è un collegamento non valido")
		return self.__citta
	def nazione(self):
		if not self.__is_valid:
			raise Exception("{self} è un collegamento non valido")
		return self.__nazione
	def is_valid(self):
		return self.__is_valid 

	def __new__(cls,citta:Citta,nazione:Nazione):
		if not citta or type(citta)!=Citta:
			raise TypeError(f"{citta} non è una Citta")
		if not nazione or type(nazione)!=Nazione:
			raise TypeError(f"{nazione} non è una Nazione")
		return super().__new__(cls)

	def __init__(self,citta:Citta,nazione:Nazione):
		self.__citta=citta
		self.__nazione=nazione
		self.__is_valid=True

	def __hash__(self):
		return hash((self.__citta,self.__nazione))

	def __eq__(self, o:any):
		if not isinstance(o,type(self)) or hash(self)!=hash(o):
			return False
		return (self.__citta,self.__nazione)==(o.citta(),o.nazione())

	@classmethod
	def _create(cls,c:Citta,n:Nazione):
		l=cls(c,n)
		c._add_citta_naz(l)
		n._add_citta_naz(l)

	@classmethod
	def _remove(cls, l:citta_naz):
		l.citta()._remove_citta_naz(l)
		l.nazione()._remove_citta_naz(l)
		self.__is_valid=False
		self.__citta=None
		self.__nazione=None

class naz_veic:
	__nazione:Nazione
	__veicolo:Veicolo

	__is_valid:bool

	def nazione(self):
		return self.__nazione
	def veicolo(self):
		return self.__veicolo
	def is_valid(self):
		return self.__is_valid

	def __new__(cls,nazione:Nazione,veicolo:Veicolo):
		if not nazione or type(nazione)!=Nazione:
			raise TypeError(f"{nazione} non è di tipo Nazione")
		if not veicolo or type(veicolo)!=Veicolo:
			raise TypeError(f"{veicolo} non è di tipo Veicolo")
		return super().__new__(cls)

	def __init__(self,nazione:Nazione,veicolo:Veicolo):
		self.__nazione=nazione
		self.__veicolo=veicolo
		self.__is_valid=True

	def __hash__(self):
		return hash((self.__nazione,self.__veicolo))

	def __eq__(self, o:any):
		if not isinstance(o,type(self)) or hash(self)!=hash(o):
			return False
		return (self.__nazione,self.__veicolo)==(o.nazione(),o.veicolo())

	@classmethod
	def _create(cls,nazione:Nazione,veicolo:Veicolo):
		l=cls(nazione,veicolo)
		l.nazione()._add_naz_veic(l)
		l.veicolo()._add_naz_veic(l)

	@classmethod
	def _remove(cls, l:naz_veic):
		l.nazione()._remove_naz_veic(l)
		l.veicolo()._remove_naz_veic(l)
		self.__is_valid=False
		self.__nazione=None
		self.__veicolo=None


#class
class Nazione:
	__nome:str #<<imm>>
	__regex_targa:set[str] #[1..*]

	#implementare associazioni
	__citta_naz:set[citta_naz]
	__naz_veic:set[naz_veic]

	def nome(self):
		return self.__nome
	def regex_targa(self):
		return frozenset(self.__regex_targa)
	def citta_naz(self):
		return frozenset(self.__citta_naz)
	def naz_veic(self):
		return frozenset(self.__naz_veic)

	def __set_nome(self, n:str):
		if not n or type(n)!=str:
			raise ValueError(f"{n} non è una str")
		self.__nome=n
	def add_regex_targa(self, v:str):
		if not v or type(v)!=str:
			raise ValueError(f"{v} non è una str")
		self.__regex_targa.add(v)
	def remove_regex_targa(self, v:str):
		if not v or type(v)!=str:
			raise ValueError(f"{v} non è una str")
		if len(self.__regex_targa)<=1:
			raise Exception(f"Non puoi togliere l'ultimo elemento del set regex_targa")
		self.__regex_targa.discard(v)

	#setter_associazioni
	def _add_citta_naz(self,l:citta_naz):
		if not l or not isinstance(l,citta_naz):
			raise TypeError(f"{l} non è un link di class citta_naz")
		if not l.is_valid():
			raise Exception(f"{l} non è un link valido")
		if l.nazione()!=self:
			raise Exception(f"{l} non mi appartiene")
		self.__citta_naz.add(l)
	def _remove_citta_naz(self,l:citta_naz):
		if not l:
			raise TypeError(f"{l} non può essere None")
		if l.nazione()!=self:
			raise Exception(f"{l} non mi appartiene")
		self.__citta_naz.remove(l)

	def _add_naz_veic(self,l:naz_veic):
		if not l or not isinstance(l,naz_veic):
			raise TypeError(f"{l} non è un link di class naz_veic")
		if not l.is_valid():
			raise Exception(f"{l} non è un link valido")
		if l.nazione()!=self:
			raise Exception(f"{l} non mi appartiene")
		self.__naz_veic.add(l)
	def _remove_naz_veic(self,l:naz_veic):
		if not l:
			raise TypeError(f"{l} non può essere None")
		if l.nazione()!=self:
			raise Exception(f"{l} non mi appartiene")
		self.__naz_veic.remove(l)

	def __new__(cls,nome:str,regex_targa:str):
		if not nome or type(nome)!=str:
			raise ValueError(f"{nome} non è una str")
		if not regex_targa or type(regex_targa)!=str:
			raise ValueError(f"{regex_targa} non è una str")
		return super().__new__(cls)

	def __init__(self,nome:str,regex_targa:str):
		self.__nome=nome
		self.__regex_targa=set()
		self.__regex_targa.add(regex_targa)
		self.__citta_naz=set()
		self.__naz_veic=set()

	def __str__(self):
		return f"{self.__nome}"

class CAP:
	__valore:str #<<imm>>

	#__cap_citta:set[cap_citta]
	#__cap_off:set[cap_off]

	def valore(self):
		return self.__valore

	def __set_valore(self, v:str):
		if not v or type(v)!=str:
			raise TypeError(f"{v} non è una str")
		if not re.fullmatch("[0-9]{5}",v):
			raise ValueError(f"{v} non segue il formato 00000 ")
		self.__valore=v

	def __new__(cls,valore:str):
		if not valore or type(valore)!=str:
			raise TypeError(f"{valore} non è una str")
		if not re.fullmatch("[0-9]{5}",valore):
			raise ValueError(f"{valore} non segue il formato 00000 ")
		return super().__new__(cls)

	def __init__(self,valore:str):
		self.__valore=valore

	def __str__(self):
		return f"{self.__valore}"

class TipoVeicolo:
	__nome:str #<<imm>>

	#__mod_tipo:set[mod_tipo]

	def nome(self):
		return self.__nome

	def __set_nome(self,nome:str):
		if not nome or type(nome)!=str:
			raise TypeError(f"{nome} non è una str")
		self.__nome=nome

	def __new__(cls,nome:str):
		if not nome or type(nome)!=str:
			raise TypeError(f"{nome} non è una str")
		return super().__new__(cls)

	def __init__(self,nome:str):
		self.__nome=nome

	def __str__(self):
		return f"{self.__nome}"

class Marca:
	__nome:str #<<imm>>

	#__mod_marca:set[mod_marca]

	def nome(self):
		return self.__nome

	def __set_nome(self,nome:str):
		if not nome or type(nome)!=str:
			raise TypeError(f"{nome} non è una str")
		self.__nome=nome

	def __new__(cls,nome:str):
		if not nome or type(nome)!=str:
			raise TypeError(f"{nome} non è una str")
		return super().__new__(cls)

	def __init__(self,nome:str):
		self.__nome=nome

	def __str__(self):
		return f"{self.__nome}"

class Citta:
	__nome:str #<<imm>>

	#da implementare poi
	__citta_pers:set[citta_pers]
	__citta_naz:citta_naz
	# __cap_citta:cap_citta
	# __citta_off:set[citta_off]

	def nome(self):
		return self.__nome
	def citta_pers(self):
		return frozenset(self.__citta_pers)

	def __set_nome(self, nome:str):
		if not nome or type(nome)!=str:
			raise ValueError(f"{nome} non è di tipo str")
		self.__nome=nome

	#setter_associazioni
	def _add_citta_pers(self,l:citta_pers):
		if not l or not isinstance(l,citta_pers):
			raise TypeError(f"{l} non è un link di class citta_pers")
		if not l.is_valid():
			raise Exception(f"{l} non è un link valido")
		if l.citta()!=self:
			raise Exception(f"{l} non mi appartiene")
		self.__citta_pers.add(l)
	def _remove_citta_pers(self,l:citta_pers):
		if not l:
			raise TypeError(f"{l} non può essere None")
		if l.citta()!=self:
			raise Exception(f"{l} non mi appartiene")
		self.__citta_pers.remove(l)

	def cambia_citta_naz(self,n:Nazione):
		if self.__citta_naz:
			citta_naz._remove(self.__citta_naz)
		citta_naz._create(self,n)

	def _add_citta_naz(self,l:citta_naz):
		if not l or not isinstance(l,citta_naz):
			raise TypeError(f"{l} non è un link di class citta_naz")
		if not l.is_valid():
			raise Exception(f"{l} non è un link valido")
		if l.citta()!=self:
			raise Exception(f"{l} non mi appartiene")
		self.__citta_naz=l
	def _remove_citta_naz(self,l:citta_naz):
		if not l:
			raise TypeError(f"{l} non può essere None")
		if l.citta()!=self:
			raise Exception(f"{l} non mi appartiene")
		self.__citta_naz=None



	def __new__(cls,nome:str,nazione:Nazione):
		if not nome or type(nome)!=str:
			raise TypeError(f"{nome} non è di tipo str")
		if not nazione or type(nazione)!=Nazione:
			raise TypeError(f"{nazione} non è di tipo Nazione")
		return super().__new__(cls)

	def __init__(self, nome:str,nazione:Nazione):
		self.__nome=nome
		self.__citta_pers=set()
		citta_naz._create(self,nazione)


	def __str__(self):
		return f"{self.__nome}"

class Modello:
	__nome:str #<<imm>>

	#__mod_veic:set[mod_veic]
	#__mod_marca:mod_marca
	#__mod_tipo:mod_tipo

	def nome(self):
		return self.__nome

	def __set_nome(self,nome:str):
		if not nome or type(nome)!=str:
			raise TypeError(f"{nome} non è una str")
		self.__nome=nome

	def __new__(cls,nome:str):
		if not nome or type(nome)!=str:
			raise TypeError(f"{nome} non è una str")
		return super().__new__(cls)

	def __init__(self,nome:str):
		self.__nome=nome

	def __str__(self):
		return f"{self.__nome}"

class Persona:
	__cf:CodiceFiscale #<<imm>>
	__nome:str #<<imm>>
	__cognome:str #<<imm>>
	__indirizzo:Indirizzo
	__telefono:Telefono
	__nascita:datetime.date|None #[0..1] <<imm>> <<poss. noto alla nascita>>
	__is_cliente:bool
	__is_dipendente:bool
	__is_direttore:bool

	#da implementare quando faccio le associazioni
	__citta_pers:citta_pers
	# __lavora:set[lavora]
	# __dirige:set[dirige]
	# __proprietario:set[proprietario]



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

	def citta_pers(self):
		return self.__citta_pers

	def __set_cf(self, cf:CodiceFiscale):
		if not cf or type(cf)!=CodiceFiscale:
			raise TypeError(f"{cf} è un cf non valido")
		self.__cf=cf
	def __set_nome(self, nome:str):
		if not nome or type(nome)!=str:
			raise TypeError(f"{nome} non è una str")
		self.__nome=nome
	def __set_cognome(self, cognome:str):
		if not cognome or type(cognome)!=str:
			raise TypeError(f"{cognome} non è una str")
		self.__cognome=cognome
	def set_indirizzo(self, indirizzo:Indirizzo):
		if not indirizzo or type(indirizzo)!=Indirizzo:
			raise TypeError(f"{indirizzo} non è un Indirizzo")
		self.__indirizzo=indirizzo
	def set_telefono(self, telefono:Telefono):
		if not telefono or type(telefono)!=Telefono:
			raise TypeError(f"{telefono} non è un Telefono")
		self.__telefono=telefono
	def __set_nascita(self, nascita:datetime.date):
		if not nascita or type(nascita)!=datetime.date:
			raise TypeError(f"{nascita} non è un datetime.date")
		self.__nascita=nascita
	def set_is_cliente(self, b:bool):
		if b is None or type(b)!=bool:
			raise TypeError(f"{b} non è un bool")
		if not (self.__is_direttore or self.__is_dipendente):
			raise ValueError(f"La persona deve avere almeno un ruolo nel sistema")
		self.__is_cliente=b
	def set_is_dipendente(self, b:bool):
		if b is None or type(b)!=bool:
			raise TypeError(f"{b} non è un bool")
		if not (self.__is_direttore or self.__is_cliente):
			raise ValueError(f"La persona deve avere almeno un ruolo nel sistema")
		self.__is_dipendente=b
	def set_is_direttore(self, b:bool, n:nascita):
		if b is None or type(b)!=bool:
			raise TypeError(f"{b} non è un bool")
		if not (self.__is_cliente or self.__is_dipendente):
			raise ValueError(f"La persona deve avere almeno un ruolo nel sistema")
		if not n or type(n)!=datetime.date:
			raise TypeError(f"{n} non è un datetime.date")
		self.__is_direttore=b
		self.__nascita=n

	#interfaccia
	def change_citta_pers(self, c:Citta):
		if not citta or type(citta)!=Citta:
			raise TypeError(f"{citta} non è una Citta")
		if self.citta_pers():
			citta_pers._remove(self.__citta_pers)
		citta_pers._create(c,self)

	#setter_associazioni
	def _add_citta_pers(self,l:citta_pers):
		if not l or not isinstance(l,citta_pers):
			raise TypeError(f"{l} non è un link di class citta_pers")
		if not l.is_valid():
			raise Exception(f"{l} non è un link valido")
		if l.persona()!=self:
			raise ValueError(f"{l} non mi appartiene")
		self.__citta_pers=l
	def _remove_citta_pers(self,l:citta_pers):
		if not l:
			raise TypeError(f"{l} non può essere None")
		if l.persona()!=self:
			raise ValueError(f"{l} non mi appartiene")
		self.__citta_pers=None


	def __new__(cls,cf:CodiceFiscale,nome:str,cognome:str,indirizzo:Indirizzo,citta:Citta,telefono:Telefono,is_cliente:bool,is_dipendente:bool,is_direttore:bool,nascita:datetime.date|None):
		if not cf or not isinstance(cf,CodiceFiscale):
			raise TypeError(f"{cf} non è un cf valido")
		if not nome or type(nome)!=str:
			raise TypeError(f"{nome} non è una str")
		if not cognome or type(cognome)!=str:
			raise TypeError(f"{cognome} non è una str")
		if not indirizzo or type(indirizzo)!=Indirizzo:
			raise TypeError(f"{indirizzo} non è un Indirizzo")
		if not citta or type(citta)!=Citta:
			raise TypeError(f"{citta} non è una Citta")
		if not telefono or type(telefono)!=Telefono:
			raise TypeError(f"{telefono} non è un Telefono")
		if is_cliente is None or type(is_cliente)!=bool:
			raise TypeError(f"{is_cliente} non è un bool")
		if is_dipendente is None or type(is_direttore)!=bool:
			raise TypeError(f"{is_dipendente} non è un bool")
		if is_direttore is None or type(is_direttore)!=bool:
			raise TypeError(f"{is_direttore} non è un bool")
		if not (is_cliente or is_direttore or is_dipendente):
			raise ValueError(f"La persona deve avere almeno un ruolo nel sistema")
		if is_direttore:
			if not nascita or type(nascita)!=datetime.date:
				raise ValueError("Un direttore necessita di una data di nascita in formato corretto YYYY-MM-DD")
		return super().__new__(cls)

	def __init__(self,cf:CodiceFiscale,nome:str,cognome:str,indirizzo:Indirizzo,citta:Citta,telefono:Telefono,is_cliente:bool,is_dipendente:bool,is_direttore:bool,nascita:datetime.date):
		self.__cf=cf
		self.__nome=nome
		self.__cognome=cognome
		self.__indirizzo=indirizzo
		self.__telefono=telefono
		self.__is_cliente=is_cliente
		self.__is_dipendente=is_dipendente
		self.__is_direttore=is_direttore
		if self.__is_direttore:
			self.__nascita=nascita
		citta_pers._create(citta,self)

	def __str__(self):
		return f"{self.__cognome} {self.__nome} [{self.__cf}]"

class Officina:
	__nome:str #<<imm>>
	__indirizzo:Indirizzo
	__telefono:Telefono

	#__citta_off:citta_off
	#__cap_off:cap_off
	#__off_rip:set[off_rip]
	#__lavora:set[lavora]
	#__dirige:dirige

	def nome(self):
		return self.__nome
	def indirizzo(self):
		return self.__indirizzo
	def telefono(self):
		return self.__telefono

	def __set_nome(self, nome:str):
		if not nome or type(nome)!=str:
			return TypeError(f"{nome} non è una str")
		self.__nome=nome
	def set_indirizzo(self, indirizzo:Indirizzo):
		if not indirizzo or type(indirizzo)!=Indirizzo:
			return TypeError(f"{indirizzo} non è un Indirizzo")
		self.__indirizzo=indirizzo
	def set_telefono(self, telefono:Telefono):
		if not telefono or type(telefono)!=Telefono:
			return TypeError(f"{telefono} non è un Telefono")
		self.__telefono=telefono

	def __new__(cls,nome:str,indirizzo:Indirizzo,telefono:Telefono):
		if not nome or type(nome)!=str:
			return TypeError(f"{nome} non è una str")
		if not indirizzo or type(indirizzo)!=Indirizzo:
			return TypeError(f"{indirizzo} non è un Indirizzo")
		if not telefono or type(telefono)!=Telefono:
			return TypeError(f"{telefono} non è un Telefono")
		return super().__new__(cls)

	def __init__(self,nome:str,indirizzo:Indirizzo,telefono:Telefono):
		self.__nome=nome
		self.__indirizzo=indirizzo
		self.__telefono=telefono

	def __str__(self):
		return f"{self.__nome} ({self.__indirizzo})"

class Veicolo:
	__targa:str #<<imm>>
	__immatricolazione:int #<<imm>>

	#__rip_veic:set[rip_veic]
	__naz_veic:naz_veic
	#__mod_veic:mod_veic
	#__proprietario:proprietario

	def targa(self):
		return self.__targa
	def immatricolazione(self):
		return self.__immatricolazione
	def naz_veic(self):
		return self.__naz_veic

	def __set_targa(self, targa:str):
		if not targa or type(targa)!=str:
			raise TypeError(f"{targa} non è una str")
		self.__targa=targa
	def __set_immatricolazione(self,imm:str):
		if not imm or type(imm)!=str:
			raise TypeError(f"{imm} non è una str")
		self.__immatricolazione=imm

	#interfaccia
	def cambia_naz_veic(self,v:Veicolo):
		if self.__naz_veic:
			naz_veic._remove(self.__naz_veic)
		naz_veic._create(self,v)

	#setter_associazioni
	def _add_naz_veic(self,l:naz_veic):
		if not l or not isinstance(l,naz_veic):
			raise TypeError(f"{l} non è un link di class naz_veic")
		if not l.is_valid():
			raise Exception(f"{l} non è un link valido")
		if l.veicolo()!=self:
			raise Exception(f"{l} non mi appartiene")
		self.__naz_veic=l
	def _remove_naz_veic(self,l:naz_veic):
		if not l:
			raise TypeError(f"{l} non può essere None")
		if l.veicolo()!=self:
			raise Exception(f"{l} non mi appartiene")
		self.__naz_veic=None

	def __new__(cls,targa:str,imm:str,nazione:Nazione):
		if not targa or type(targa)!=str:
			raise TypeError(f"{targa} non è una str")
		if not imm or type(imm)!=str:
			raise TypeError(f"{imm} non è una str")
		if not nazione or type(nazione)!=Nazione:
			raise TypeError(f"{nazione} non è una Nazione")
		return super().__new__(cls)

	def __init__(self,targa:str,imm:str,nazione:Nazione):
		self.__targa=targa
		self.__immatricolazione=imm
		naz_veic._create(nazione,self)

	def __str__(self):
		return f"{self.__targa} ({self.__immatricolazione})"

class Riparazione:
	__codice:str #<<imm>>
	__accettazione:datetime.date #<<imm>>
	__riconsegna:datetime.date
	__is_terminata:bool

	#__off_rip:off_rip
	#__rip_veic:rip_veic

	def codice(self):
		return self.__codice
	def accettazione(self):
		return self.__accettazione
	def riconsegna(self):
		return self.__riconsegna
	def is_terminata(self):
		return self.__is_terminata

	def __set_codice(self, codice:str):
		if not codice or type(codice)!=str:
			return TypeError(f"{codice} non è una str")
		self.__codice=codice
	def __set_accettazione(self, accettazione:datetime.date):
		if not accettazione or type(accettazione)!=datetime.date:
			raise TypeError(f"{accettazione} non è una date")
		self.__accettazione=accettazione
	def set_is_terminata(self, riconsegna:datetime.date):
		if not riconsegna or type(riconsegna)!=datetime.date:
			raise TypeError(f"{riconsegna} non è una date")
		self.__is_terminata=True
		self.__riconsegna=riconsegna

	def __new__(cls,codice:str,accettazione:datetime.date):
		if not codice or type(codice)!=str:
			return TypeError(f"{codice} non è una str")
		if not accettazione or type(accettazione)!=datetime.date:
			raise TypeError(f"{accettazione} non è una date")
		return super().__new__(cls)

	def __init__(self,codice:str,accettazione:datetime.date):
		self.__codice=codice
		self.__accettazione=accettazione
		self.__is_terminata=False
		self.__riconsegna=None

	def __str__(self):
		if self.__is_terminata:
			return f"{self.__codice} Inizio: {self.__accettazione} Fine: {self.__riconsegna}"
		return f"{self.__codice} Inizio: {self.__accettazione}"



#UI
def ui():
	pass


#main
def main():
	naz1=Nazione("Italia","bho")
	c1=Citta("Roma",naz1)
	print(naz1.citta_naz())
	p1=Persona(CodiceFiscale("SLVFVN00R29H501J"),"Flaviano","Salvucci",Indirizzo("Via delle quote","15"),c1,Telefono("3662293122"),False,True,False,None)
	print(c1.citta_pers())
	

if __name__ == "__main__":
	sys.exit(main())