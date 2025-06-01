(define (problem lightsout-problem)
  (:domain lightsout-domain)
  (:objects
    c11 c12 c13 c14
    c21 c22 c23 c24
    c31 c32 c33 c34
    c41 c42 c43 c44 - celda
  )
  (:init
    ;; Definir relaciones de vecindad
    (vecino c11 c21) (vecino c11 c12)
    (vecino c12 c22) (vecino c12 c11) (vecino c12 c13)
    (vecino c13 c23) (vecino c13 c12) (vecino c13 c14)
    (vecino c14 c24) (vecino c14 c13)

    (vecino c21 c11) (vecino c21 c31) (vecino c21 c22)
    (vecino c22 c12) (vecino c22 c32) (vecino c22 c21) (vecino c22 c23)
    (vecino c23 c13) (vecino c23 c33) (vecino c23 c22) (vecino c23 c24)
    (vecino c24 c14) (vecino c24 c34) (vecino c24 c23)

    (vecino c31 c21) (vecino c31 c41) (vecino c31 c32)
    (vecino c32 c22) (vecino c32 c42) (vecino c32 c31) (vecino c32 c33)
    (vecino c33 c23) (vecino c33 c43) (vecino c33 c32) (vecino c33 c34)
    (vecino c34 c24) (vecino c34 c44) (vecino c34 c33)

    (vecino c41 c31) (vecino c41 c42)
    (vecino c42 c32) (vecino c42 c41) (vecino c42 c43)
    (vecino c43 c33) (vecino c43 c42) (vecino c43 c44)
    (vecino c44 c34) (vecino c44 c43)

    ;; Todas las celdas comienzan apagadas
    (not (encendida c11)) (not (encendida c12)) (not (encendida c13)) (not (encendida c14))
    (not (encendida c21)) (not (encendida c22)) (not (encendida c23)) (not (encendida c24))
    (not (encendida c31)) (not (encendida c32)) (not (encendida c33)) (not (encendida c34))
    (not (encendida c41)) (not (encendida c42)) (not (encendida c43)) (not (encendida c44))
  )

  (:goal
    (and
      (encendida c11) (encendida c12) (encendida c13) (encendida c14)
      (encendida c21) (encendida c22) (encendida c23) (encendida c24)
      (encendida c31) (encendida c32) (encendida c33) (encendida c34)
      (encendida c41) (encendida c42) (encendida c43) (encendida c44)
    )
  )
)
