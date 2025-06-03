(define (problem lightsout-problem)
  (:domain lightsout-domain)
  (:objects
    c11 c12 c13 c14 c15 c16
    c21 c22 c23 c24 c25 c26
    c31 c32 c33 c34 c35 c36
    c41 c42 c43 c44 c45 c46
    c51 c52 c53 c54 c55 c56 - celda
  )
  (:init
    ;; Definir relaciones de vecindad
    (vecino c11 c21) (vecino c11 c12)
    (vecino c12 c22) (vecino c12 c11) (vecino c12 c13)
    (vecino c13 c23) (vecino c13 c12) (vecino c13 c14)
    (vecino c14 c24) (vecino c14 c13) (vecino c14 c15)
    (vecino c15 c25) (vecino c15 c14) (vecino c15 c16)
    (vecino c16 c26) (vecino c16 c15)

    (vecino c21 c11) (vecino c21 c31) (vecino c21 c22)
    (vecino c22 c12) (vecino c22 c32) (vecino c22 c21) (vecino c22 c23)
    (vecino c23 c13) (vecino c23 c33) (vecino c23 c22) (vecino c23 c24)
    (vecino c24 c14) (vecino c24 c34) (vecino c24 c23) (vecino c24 c25)
    (vecino c25 c15) (vecino c25 c35) (vecino c25 c24) (vecino c25 c26)
    (vecino c26 c16) (vecino c26 c36) (vecino c26 c25)

    (vecino c31 c21) (vecino c31 c41) (vecino c31 c32)
    (vecino c32 c22) (vecino c32 c42) (vecino c32 c31) (vecino c32 c33)
    (vecino c33 c23) (vecino c33 c43) (vecino c33 c32) (vecino c33 c34)
    (vecino c34 c24) (vecino c34 c44) (vecino c34 c33) (vecino c34 c35)
    (vecino c35 c25) (vecino c35 c45) (vecino c35 c34) (vecino c35 c36)
    (vecino c36 c26) (vecino c36 c46) (vecino c36 c35)

    (vecino c41 c31) (vecino c41 c51) (vecino c41 c42)
    (vecino c42 c32) (vecino c42 c52) (vecino c42 c41) (vecino c42 c43)
    (vecino c43 c33) (vecino c43 c53) (vecino c43 c42) (vecino c43 c44)
    (vecino c44 c34) (vecino c44 c54) (vecino c44 c43) (vecino c44 c45)
    (vecino c45 c35) (vecino c45 c55) (vecino c45 c44) (vecino c45 c46)
    (vecino c46 c36) (vecino c46 c56) (vecino c46 c45)

    (vecino c51 c41) (vecino c51 c52)
    (vecino c52 c42) (vecino c52 c51) (vecino c52 c53)
    (vecino c53 c43) (vecino c53 c52) (vecino c53 c54)
    (vecino c54 c44) (vecino c54 c53) (vecino c54 c55)
    (vecino c55 c45) (vecino c55 c54) (vecino c55 c56)
    (vecino c56 c46) (vecino c56 c55)

    ;; Todas las celdas comienzan apagadas
    (not (encendida c11)) (not (encendida c12)) (not (encendida c13)) (not (encendida c14)) (not (encendida c15)) (not (encendida c16))
    (not (encendida c21)) (not (encendida c22)) (not (encendida c23)) (not (encendida c24)) (not (encendida c25)) (not (encendida c26))
    (not (encendida c31)) (not (encendida c32)) (not (encendida c33)) (not (encendida c34)) (not (encendida c35)) (not (encendida c36))
    (not (encendida c41)) (not (encendida c42)) (not (encendida c43)) (not (encendida c44)) (not (encendida c45)) (not (encendida c46))
    (not (encendida c51)) (not (encendida c52)) (not (encendida c53)) (not (encendida c54)) (not (encendida c55)) (not (encendida c56))
  )

  (:goal
    (and
      (encendida c11) (encendida c12) (encendida c13) (encendida c14) (encendida c15) (encendida c16)
      (encendida c21) (encendida c22) (encendida c23) (encendida c24) (encendida c25) (encendida c26)
      (encendida c31) (encendida c32) (encendida c33) (encendida c34) (encendida c35) (encendida c36)
      (encendida c41) (encendida c42) (encendida c43) (encendida c44) (encendida c45) (encendida c46)
      (encendida c51) (encendida c52) (encendida c53) (encendida c54) (encendida c55) (encendida c56)
    )
  )
)
