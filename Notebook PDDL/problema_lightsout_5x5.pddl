(define
	(problem lightsout5x5)
	(:domain lightsout)
	(:objects
		C1 C2 C3 C4 C5 - columna
		F1 F2 F3 F4 F5 - fila
	)
	(:init (not (encendida F1 C1)) (not (encendida F1 C2)) (not (encendida F1 C3)) (not (encendida F1 C4)) (not (encendida F1 C5)) (not (encendida F2 C1)) (not (encendida F2 C2)) (not (encendida F2 C3)) (not (encendida F2 C4)) (not (encendida F2 C5)) (not (encendida F3 C1)) (not (encendida F3 C2)) (not (encendida F3 C3)) (not (encendida F3 C4)) (not (encendida F3 C5)) (not (encendida F4 C1)) (not (encendida F4 C2)) (not (encendida F4 C3)) (not (encendida F4 C4)) (not (encendida F4 C5)) (not (encendida F5 C1)) (not (encendida F5 C2)) (not (encendida F5 C3)) (not (encendida F5 C4)) (not (encendida F5 C5)))
	(:goal (and (encendida F1 C1) (encendida F1 C2) (encendida F1 C3) (encendida F1 C4) (encendida F1 C5) (encendida F2 C1) (encendida F2 C2) (encendida F2 C3) (encendida F2 C4) (encendida F2 C5) (encendida F3 C1) (encendida F3 C2) (encendida F3 C3) (encendida F3 C4) (encendida F3 C5) (encendida F4 C1) (encendida F4 C2) (encendida F4 C3) (encendida F4 C4) (encendida F4 C5) (encendida F5 C1) (encendida F5 C2) (encendida F5 C3) (encendida F5 C4) (encendida F5 C5)))
)
