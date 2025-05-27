(define
	(domain lightsout)
	(:requirements :strips :typing)
	(:types
		columna fila - object
	)
	(:predicates
		(encendida ?f - fila ?c - columna)
	)
	(:action pulsar
		:parameters (?f - fila ?c - columna)
		:precondition (and )
		:effect (and (not (encendida ?f ?c)) (not (encendida ?f-1 ?c0)) (not (encendida ?f1 ?c0)) (not (encendida ?f0 ?c-1)) (not (encendida ?f0 ?c1)))
	)
)