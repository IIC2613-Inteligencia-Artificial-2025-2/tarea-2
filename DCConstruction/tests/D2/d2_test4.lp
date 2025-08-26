#const maxz = 0.
ancho(8). alto(8).

% objetivo: una figura ... curiosa
objetivo(0..7,0,azul).
objetivo(0..7,7,azul).
objetivo(0,1..6,azul).
objetivo(7,1..6,azul).
objetivo(1..6,4,rojo).
objetivo(4,1..6,rojo).
objetivo(1..3,1..3,amarillo).
objetivo(5..6,1..3,verde).
objetivo(1..3,5..6,verde).
objetivo(5..6,5..6,amarillo).

% inventario
cupo(lineal2h, 20).
cupo(lineal2v, 20).
cupo(lineal3h, 16).
cupo(lineal3v, 12).
cupo(lineal4h, 8).
cupo(lineal4v, 8).
cupo(cuadrado2x2, 10).
cupo(l2x3norte1, 3).
cupo(l2x3norte2, 3).
cupo(l2x3este1, 3).
cupo(l2x3este2, 3).
cupo(l2x3sur1, 3).
cupo(l2x3sur2, 3).
cupo(l2x3oeste1, 3).
cupo(l2x3oeste2, 3).
