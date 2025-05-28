(define (domain lightsout)
  (:requirements :strips :typing :negative-preconditions :conditional-effects :forall)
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
        (when (vecino ?c ?n)
          (and
            (when (encendida ?n) (not (encendida ?n)))
            (when (not(encendida ?n)) (encendida ?n))
          )
        )
      )
    )
  )
)
