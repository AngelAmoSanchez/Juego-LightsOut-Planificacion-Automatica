(define (problem problem_lightsout)
  (:domain lightsout)
  
  (:objects
    c11  c12  c13  c14  c15
    c21  c22  c23  c24  c25
    c31  c32  c33  c34  c35
    c41  c42  c43  c44  c45
    c51  c52  c53  c54  c55 - celda
  )
  
  (:init
    (not (encendida c11)) (not (encendida c12)) (not (encendida c13)) (not (encendida c14)) (not (encendida c15))
    (not (encendida c21)) (not (encendida c22)) (not (encendida c23)) (not (encendida c24)) (not (encendida c25))
    (not (encendida c31)) (not (encendida c32)) (not (encendida c33)) (not (encendida c34)) (not (encendida c35))
    (not (encendida c41)) (not (encendida c42)) (not (encendida c43)) (not (encendida c44)) (not (encendida c45))
    (not (encendida c51)) (not (encendida c52)) (not (encendida c53)) (not (encendida c54)) (not (encendida c55))
  )

  (:goal
    (and
      (encendida c11) (encendida c12) (encendida c13) (encendida c14) (encendida c15)
      (encendida c21) (encendida c22) (encendida c23) (encendida c24) (encendida c25)
      (encendida c31) (encendida c32) (encendida c33) (encendida c34) (encendida c35)
      (encendida c41) (encendida c42) (encendida c43) (encendida c44) (encendida c45)
      (encendida c51) (encendida c52) (encendida c53) (encendida c54) (encendida c55)
    )
  )
)
