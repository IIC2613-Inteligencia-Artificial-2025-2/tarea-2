#const maxz = 2.
ancho(6). alto(8).

% objetivo: Una casita :D
objetivo(0, 3..6, rojo).
objetivo(5, 3..6, rojo).
objetivo(1..4, 6, rojo).
objetivo(0, 2, amarillo).
objetivo(5, 2, amarillo).
objetivo(1..4, 3, rojo).
objetivo(1..4, 2, rojo).
objetivo(2..3, 1, rojo).
objetivo(1, 1, amarillo).
objetivo(4, 1, amarillo).
objetivo(2..3, 0, amarillo).

% inventario
cupo(lineal2h, 8).
cupo(lineal2v, 8).
cupo(lineal3h, 10).
cupo(lineal3v, 10).
cupo(lineal4h, 4).
cupo(lineal4v, 4).
cupo(cuadrado2x2, 6).
cupo(l2x3norte1, 4).
cupo(l2x3norte2, 4).
cupo(l2x3este1, 4).
cupo(l2x3este2, 4).
cupo(l2x3sur1, 4).
cupo(l2x3sur2, 4).
cupo(l2x3oeste1, 4).
cupo(l2x3oeste2, 4).
