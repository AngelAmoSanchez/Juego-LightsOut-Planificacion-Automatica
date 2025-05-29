(define (domain lightsout)
  (:requirements :strips :typing :negative-preconditions :conditional-effects)
  (:types celda)

  (:predicates
    (encendida ?c - celda)
    (vecino ?c1 ?c2 - celda)
  )

  (:action pulsar
    :parameters (?c - celda)
    :precondition ()
    :effect (and
      ;; toggle celda pulsada
      (when (encendida ?c)  (not (encendida ?c)))
      (when (not (encendida ?c)) (encendida ?c))

      ;; toggle vecinos
      (forall (?n - celda)
        (when (and (vecino ?c ?n) (encendida ?n)) (not (encendida ?n)))
			  (when (and (vecino ?c ?n) (not (encendida ?n))) (encendida ?n))
      )
    )
  )
)
